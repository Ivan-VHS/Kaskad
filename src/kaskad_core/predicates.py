"""Predicate DAG, finite-domain contracts, and bounded cascade evaluation.

K3 arithmetic remains a separate package. This module owns predicate graphs and
their deterministic execution contract.
"""
from __future__ import annotations

import copy
import hashlib
import heapq
import json
import math
from collections import defaultdict, deque
from dataclasses import dataclass
from enum import Enum
from types import MappingProxyType
from typing import Any, Callable, Mapping


class KaskadError(ValueError):
    """Base error for the predicate engine."""


class GraphValidationError(KaskadError):
    def __init__(self, errors: tuple[str, ...]):
        self.errors = errors
        super().__init__("; ".join(errors))


class CascadeConvergenceError(KaskadError):
    """A bounded cyclic component did not reach a fixed point."""


class DomainError(KaskadError):
    """An algebraic domain or value is incompatible with an operation."""


class EdgeKind(str, Enum):
    DATA = "DATA"
    GUARD = "GUARD"
    INVALIDATE = "INVALIDATE"
    MOD_RESIDUE = "MOD_RESIDUE"
    FALLBACK = "FALLBACK"


class DomainKind(str, Enum):
    RING_ZM = "ring_zm"
    FIELD_GF = "field_gf"
    CUSTOM_NT = "custom_nt"


def _integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _prime_64(value: int) -> bool:
    """Deterministic Miller-Rabin primality test for unsigned 64-bit integers."""
    if value < 2 or value >= 1 << 64:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for prime in small:
        if value == prime:
            return True
        if value % prime == 0:
            return False
    odd = value - 1
    shifts = 0
    while odd % 2 == 0:
        odd //= 2
        shifts += 1
    for base in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if base % value == 0:
            continue
        witness = pow(base, odd, value)
        if witness in (1, value - 1):
            continue
        for _ in range(shifts - 1):
            witness = (witness * witness) % value
            if witness == value - 1:
                break
        else:
            return False
    return True


def _trim_poly(values: list[int]) -> list[int]:
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return values


def _poly_sub(left: list[int], right: list[int], prime: int) -> list[int]:
    size = max(len(left), len(right))
    result = [0] * size
    for index in range(size):
        a = left[index] if index < len(left) else 0
        b = right[index] if index < len(right) else 0
        result[index] = (a - b) % prime
    return _trim_poly(result)


def _poly_divmod(left: list[int], right: list[int], prime: int) -> tuple[list[int], list[int]]:
    dividend = _trim_poly(left[:])
    divisor = _trim_poly(right[:])
    if divisor == [0]:
        raise DomainError("polynomial divisor must be non-zero")
    quotient = [0] * max(1, len(dividend) - len(divisor) + 1)
    inverse = pow(divisor[-1], prime - 2, prime)
    while dividend != [0] and len(dividend) >= len(divisor):
        shift = len(dividend) - len(divisor)
        factor = (dividend[-1] * inverse) % prime
        quotient[shift] = factor
        for index, coefficient in enumerate(divisor):
            dividend[index + shift] = (
                dividend[index + shift] - factor * coefficient
            ) % prime
        _trim_poly(dividend)
    return _trim_poly(quotient), dividend


def _poly_gcd(left: list[int], right: list[int], prime: int) -> list[int]:
    a, b = _trim_poly(left[:]), _trim_poly(right[:])
    while b != [0]:
        _, remainder = _poly_divmod(a, b, prime)
        a, b = b, remainder
    if a == [0]:
        return a
    scale = pow(a[-1], prime - 2, prime)
    return _trim_poly([(item * scale) % prime for item in a])


def _poly_mul_mod(
    left: list[int], right: list[int], modulus_poly: list[int], prime: int
) -> list[int]:
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] = (product[i + j] + a * b) % prime
    return _poly_divmod(product, modulus_poly, prime)[1]


def _poly_pow_mod(
    base: list[int], exponent: int, modulus_poly: list[int], prime: int
) -> list[int]:
    result = [1]
    factor = _poly_divmod(base, modulus_poly, prime)[1]
    power = exponent
    while power:
        if power & 1:
            result = _poly_mul_mod(result, factor, modulus_poly, prime)
        power >>= 1
        if power:
            factor = _poly_mul_mod(factor, factor, modulus_poly, prime)
    return result


def _prime_divisors(value: int) -> tuple[int, ...]:
    factors: list[int] = []
    divisor = 2
    remaining = value
    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            factors.append(divisor)
            while remaining % divisor == 0:
                remaining //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if remaining > 1:
        factors.append(remaining)
    return tuple(factors)


def _irreducible_poly(poly: tuple[int, ...], prime: int, degree: int) -> bool:
    """Rabin irreducibility test for a monic polynomial over GF(prime)."""
    modulus_poly = list(poly)
    x = [0, 1]
    for factor in _prime_divisors(degree):
        power = x
        for _ in range(degree // factor):
            power = _poly_pow_mod(power, prime, modulus_poly, prime)
        if _poly_gcd(_poly_sub(power, x, prime), modulus_poly, prime) != [1]:
            return False
    power = x
    for _ in range(degree):
        power = _poly_pow_mod(power, prime, modulus_poly, prime)
    return power == _poly_divmod(x, modulus_poly, prime)[1]


def _json_value(value: Any, path: str = "$") -> None:
    if value is None or isinstance(value, (str, bool)):
        return
    if _integer(value):
        return
    if isinstance(value, float):
        if not math.isfinite(value):
            raise KaskadError(f"{path} must not contain a non-finite number")
        return
    if isinstance(value, (list, tuple)):
        for index, item in enumerate(value):
            _json_value(item, f"{path}[{index}]")
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise KaskadError(f"{path} contains a non-text object key")
            _json_value(item, f"{path}.{key}")
        return
    raise KaskadError(f"{path} is not a JSON-compatible value")


def _canonical_json(value: Any) -> bytes:
    _json_value(value)
    return json.dumps(
        value,
        ensure_ascii=False,
        allow_nan=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")


@dataclass(frozen=True, slots=True)
class DomainDescriptor:
    domain_id: str
    kind: DomainKind | str
    modulus: int
    degree: int = 1
    axiom_hash: str = ""
    max_cascade_iter: int = 64
    extension_polynomial: tuple[int, ...] = ()

    def validate(self) -> tuple[str, ...]:
        errors: list[str] = []
        try:
            kind = DomainKind(self.kind)
        except (TypeError, ValueError):
            return ("unsupported algebraic domain kind",)
        if not isinstance(self.domain_id, str) or not self.domain_id.strip():
            errors.append("domain_id must be non-empty text")
        if not _integer(self.modulus) or not 2 <= self.modulus < 1 << 64:
            errors.append("modulus must be an unsigned 64-bit integer greater than one")
        if not _integer(self.degree) or not 1 <= self.degree <= 16:
            errors.append("degree must be an integer in [1, 16]")
        if not _integer(self.max_cascade_iter) or not 1 <= self.max_cascade_iter <= 4096:
            errors.append("max_cascade_iter must be an integer in [1, 4096]")
        if errors:
            return tuple(errors)
        if kind is DomainKind.RING_ZM:
            if self.degree != 1 or self.extension_polynomial:
                errors.append("Z/mZ requires degree 1 and no extension polynomial")
        elif kind is DomainKind.FIELD_GF:
            if not _prime_64(self.modulus):
                errors.append("GF domain characteristic must be prime")
            if self.degree == 1:
                if self.extension_polynomial:
                    errors.append("GF(p) does not accept an extension polynomial")
            else:
                poly = self.extension_polynomial
                if (
                    len(poly) != self.degree + 1
                    or any(not _integer(item) or not 0 <= item < self.modulus for item in poly)
                    or poly[-1] != 1
                ):
                    errors.append("GF(p^k) requires a monic degree-k polynomial over GF(p)")
                elif not _irreducible_poly(poly, self.modulus, self.degree):
                    errors.append("GF(p^k) extension polynomial must be irreducible")
        elif kind is DomainKind.CUSTOM_NT:
            if not isinstance(self.axiom_hash, str) or not self.axiom_hash:
                errors.append("custom number theory domain requires axiom_hash")
        return tuple(errors)

    def _field_coefficients(self, value: int) -> list[int]:
        capacity = self.modulus ** self.degree
        if not _integer(value) or not 0 <= value < capacity:
            raise DomainError(f"value must be an integer in [0, {capacity})")
        coefficients: list[int] = []
        remaining = value
        for _ in range(self.degree):
            coefficients.append(remaining % self.modulus)
            remaining //= self.modulus
        return coefficients

    def _pack_field(self, coefficients: list[int]) -> int:
        result = 0
        multiplier = 1
        for index in range(self.degree):
            coefficient = coefficients[index] if index < len(coefficients) else 0
            result += (coefficient % self.modulus) * multiplier
            multiplier *= self.modulus
        return result

    def add(self, left: int, right: int) -> int:
        errors = self.validate()
        if errors:
            raise DomainError("; ".join(errors))
        kind = DomainKind(self.kind)
        if kind is DomainKind.CUSTOM_NT:
            raise DomainError("custom number theory domains do not expose built-in arithmetic")
        if kind is DomainKind.RING_ZM:
            if not _integer(left) or not _integer(right):
                raise DomainError("ring operands must be integers")
            return (left + right) % self.modulus
        a = self._field_coefficients(left)
        b = self._field_coefficients(right)
        return self._pack_field([(x + y) % self.modulus for x, y in zip(a, b)])

    def multiply(self, left: int, right: int) -> int:
        errors = self.validate()
        if errors:
            raise DomainError("; ".join(errors))
        kind = DomainKind(self.kind)
        if kind is DomainKind.CUSTOM_NT:
            raise DomainError("custom number theory domains do not expose built-in arithmetic")
        if kind is DomainKind.RING_ZM:
            if not _integer(left) or not _integer(right):
                raise DomainError("ring operands must be integers")
            return (left * right) % self.modulus
        a = self._field_coefficients(left)
        b = self._field_coefficients(right)
        if self.degree == 1:
            return (a[0] * b[0]) % self.modulus
        product = [0] * (2 * self.degree - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                product[i + j] = (product[i + j] + x * y) % self.modulus
        reduced = _poly_divmod(product, list(self.extension_polynomial), self.modulus)[1]
        return self._pack_field(reduced)

    def to_dict(self) -> dict[str, Any]:
        return {
            "domain_id": self.domain_id,
            "kind": DomainKind(self.kind).value,
            "modulus": self.modulus,
            "degree": self.degree,
            "axiom_hash": self.axiom_hash,
            "max_cascade_iter": self.max_cascade_iter,
            "extension_polynomial": list(self.extension_polynomial),
        }


@dataclass(frozen=True, slots=True)
class GraphNode:
    uid: str
    label: str = ""
    step_budget: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return {"uid": self.uid, "label": self.label, "step_budget": self.step_budget}


@dataclass(frozen=True, slots=True)
class GraphEdge:
    source: str
    target: str
    kind: EdgeKind | str = EdgeKind.DATA
    domain_id: str | None = None
    residue: int | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "target": self.target,
            "kind": EdgeKind(self.kind).value,
            "domain_id": self.domain_id,
            "residue": self.residue,
        }


@dataclass(frozen=True, slots=True)
class PredicateGraph:
    nodes: tuple[GraphNode, ...]
    edges: tuple[GraphEdge, ...]
    domains: tuple[DomainDescriptor, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": "kaskad.predicate-graph.v1",
            "domains": [item.to_dict() for item in sorted(self.domains, key=lambda item: item.domain_id)],
            "nodes": [item.to_dict() for item in sorted(self.nodes, key=lambda item: item.uid)],
            "edges": [
                item.to_dict()
                for item in sorted(
                    self.edges,
                    key=lambda item: (
                        item.source,
                        item.target,
                        EdgeKind(item.kind).value,
                        item.domain_id or "",
                        -1 if item.residue is None else item.residue,
                    ),
                )
            ],
        }

    @property
    def graph_hash(self) -> str:
        return hashlib.sha256(_canonical_json(self.to_dict())).hexdigest()


@dataclass(frozen=True, slots=True)
class GraphLimits:
    max_nodes: int = 512
    max_edges: int = 4096
    max_in_degree: int = 64
    max_out_degree: int = 64
    max_scc_iterations: int = 256


@dataclass(frozen=True, slots=True)
class CompiledPlan:
    graph: PredicateGraph
    components: tuple[tuple[str, ...], ...]
    iteration_budgets: tuple[tuple[tuple[str, ...], int], ...]

    @property
    def graph_hash(self) -> str:
        return self.graph.graph_hash

    def to_dict(self) -> dict[str, Any]:
        graph = self.graph.to_dict()
        return {
            "schema": "kaskad.predicate-plan.v1",
            "graph_schema": graph["schema"],
            "graph_hash": self.graph_hash,
            "domains": graph["domains"],
            "nodes": graph["nodes"],
            "edges": graph["edges"],
            "components": [list(component) for component in self.components],
            "iteration_budgets": [
                {"component": list(component), "max_iterations": budget}
                for component, budget in self.iteration_budgets
            ],
        }


@dataclass(frozen=True, slots=True)
class CascadeResult:
    epoch: int
    graph_hash: str
    state_hash: str
    values: Mapping[str, Any]
    executed: tuple[str, ...]
    skipped: tuple[str, ...]
    invalidated: tuple[str, ...]
    iterations: int


Evaluator = Callable[[GraphNode, Mapping[str, Any], Mapping[str, Any]], Any]


def _components(graph: PredicateGraph) -> tuple[tuple[str, ...], ...]:
    nodes = {node.uid for node in graph.nodes}
    adjacency: dict[str, list[str]] = {uid: [] for uid in nodes}
    for edge in graph.edges:
        if edge.target in nodes and edge.source in nodes:
            adjacency[edge.source].append(edge.target)
    for values in adjacency.values():
        values.sort()

    index = 0
    indices: dict[str, int] = {}
    lowlink: dict[str, int] = {}
    stack: list[str] = []
    on_stack: set[str] = set()
    found: list[tuple[str, ...]] = []

    def visit(uid: str) -> None:
        nonlocal index
        indices[uid] = index
        lowlink[uid] = index
        index += 1
        stack.append(uid)
        on_stack.add(uid)
        for target in adjacency[uid]:
            if target not in indices:
                visit(target)
                lowlink[uid] = min(lowlink[uid], lowlink[target])
            elif target in on_stack:
                lowlink[uid] = min(lowlink[uid], indices[target])
        if lowlink[uid] == indices[uid]:
            members: list[str] = []
            while True:
                current = stack.pop()
                on_stack.remove(current)
                members.append(current)
                if current == uid:
                    break
            found.append(tuple(sorted(members)))

    for uid in sorted(nodes):
        if uid not in indices:
            visit(uid)

    component_of = {uid: number for number, group in enumerate(found) for uid in group}
    outgoing: dict[int, set[int]] = {number: set() for number in range(len(found))}
    indegree = {number: 0 for number in range(len(found))}
    for edge in graph.edges:
        left = component_of[edge.source]
        right = component_of[edge.target]
        if left != right and right not in outgoing[left]:
            outgoing[left].add(right)
            indegree[right] += 1

    ready: list[tuple[str, int]] = []
    for number, degree in indegree.items():
        if degree == 0:
            heapq.heappush(ready, (found[number][0], number))
    ordered: list[tuple[str, ...]] = []
    while ready:
        _, number = heapq.heappop(ready)
        ordered.append(found[number])
        for target in sorted(outgoing[number], key=lambda item: found[item][0]):
            indegree[target] -= 1
            if indegree[target] == 0:
                heapq.heappush(ready, (found[target][0], target))
    return tuple(ordered)


def validate_graph(
    graph: PredicateGraph,
    limits: GraphLimits = GraphLimits(),
) -> tuple[str, ...]:
    errors: list[str] = []
    if not isinstance(graph, PredicateGraph):
        return ("graph must be a PredicateGraph instance",)
    for name in ("max_nodes", "max_edges", "max_in_degree", "max_out_degree", "max_scc_iterations"):
        value = getattr(limits, name)
        if not _integer(value) or value < 1:
            errors.append(f"limits.{name} must be a positive integer")
    if errors:
        return tuple(errors)
    if limits.max_nodes > 800:
        return ("limits.max_nodes must not exceed the Python reference recursion bound (800)",)
    if len(graph.nodes) > limits.max_nodes:
        errors.append("node budget exceeded")
    if len(graph.edges) > limits.max_edges:
        errors.append("edge budget exceeded")
    if not graph.nodes:
        errors.append("graph must contain at least one node")

    node_ids: set[str] = set()
    for node in graph.nodes:
        if not isinstance(node.uid, str) or not node.uid.strip():
            errors.append("node uid must be non-empty text")
            continue
        if node.uid in node_ids:
            errors.append(f"duplicate node uid: {node.uid}")
        node_ids.add(node.uid)
        if not isinstance(node.label, str):
            errors.append(f"invalid node label: {node.uid}")
        if node.step_budget is not None and (
            not _integer(node.step_budget) or not 1 <= node.step_budget <= limits.max_scc_iterations
        ):
            errors.append(f"invalid step_budget: {node.uid}")

    domain_map: dict[str, DomainDescriptor] = {}
    for domain in graph.domains:
        if not isinstance(domain, DomainDescriptor):
            errors.append("domain entry must be a DomainDescriptor")
            continue
        for issue in domain.validate():
            errors.append(f"domain {domain.domain_id}: {issue}")
        if domain.domain_id in domain_map:
            errors.append(f"duplicate domain_id: {domain.domain_id}")
        domain_map[domain.domain_id] = domain

    seen_edges: set[tuple[str, str, str]] = set()
    indegree: dict[str, int] = defaultdict(int)
    outdegree: dict[str, int] = defaultdict(int)
    for edge in graph.edges:
        if not isinstance(edge, GraphEdge):
            errors.append("edge entry must be a GraphEdge")
            continue
        if edge.source not in node_ids or edge.target not in node_ids:
            errors.append(f"dangling edge: {edge.source}->{edge.target}")
            continue
        try:
            kind = EdgeKind(edge.kind)
        except (TypeError, ValueError):
            errors.append(f"unsupported edge kind: {edge.kind}")
            continue
        key = (edge.source, edge.target, kind.value)
        if key in seen_edges:
            errors.append(f"duplicate edge: {edge.source}->{edge.target}:{kind.value}")
        seen_edges.add(key)
        indegree[edge.target] += 1
        outdegree[edge.source] += 1
        if kind is EdgeKind.MOD_RESIDUE:
            domain = domain_map.get(edge.domain_id or "")
            if domain is None:
                errors.append(f"MOD_RESIDUE edge requires a known domain: {edge.source}->{edge.target}")
            elif DomainKind(domain.kind) not in (DomainKind.RING_ZM, DomainKind.FIELD_GF) or domain.degree != 1:
                errors.append(f"MOD_RESIDUE edge requires a ring or prime field: {edge.source}->{edge.target}")
            if domain is not None and (
                not _integer(edge.residue) or not 0 <= edge.residue < domain.modulus
            ):
                errors.append(f"MOD_RESIDUE edge has an invalid residue: {edge.source}->{edge.target}")
        elif edge.domain_id is not None or edge.residue is not None:
            errors.append(f"non-residue edge carries modular metadata: {edge.source}->{edge.target}")

    for uid in sorted(node_ids):
        if indegree[uid] > limits.max_in_degree:
            errors.append(f"in-degree budget exceeded: {uid}")
        if outdegree[uid] > limits.max_out_degree:
            errors.append(f"out-degree budget exceeded: {uid}")

    if errors:
        return tuple(errors)

    self_edges = {(edge.source, edge.target) for edge in graph.edges if edge.source == edge.target}
    for component in _components(graph):
        cyclic = len(component) > 1 or (component[0], component[0]) in self_edges
        if cyclic:
            for uid in component:
                node = next(item for item in graph.nodes if item.uid == uid)
                if node.step_budget is None:
                    errors.append(f"cyclic SCC node lacks step_budget: {uid}")
    return tuple(errors)


def compile_graph(
    graph: PredicateGraph,
    limits: GraphLimits = GraphLimits(),
) -> CompiledPlan:
    errors = validate_graph(graph, limits)
    if errors:
        raise GraphValidationError(errors)
    self_edges = {(edge.source, edge.target) for edge in graph.edges if edge.source == edge.target}
    budgets: list[tuple[tuple[str, ...], int]] = []
    node_map = {node.uid: node for node in graph.nodes}
    for component in _components(graph):
        cyclic = len(component) > 1 or (component[0], component[0]) in self_edges
        if cyclic:
            budget = min(node_map[uid].step_budget for uid in component if node_map[uid].step_budget is not None)
            budgets.append((component, budget))
    return CompiledPlan(graph, _components(graph), tuple(budgets))


def _changed(left: Any, right: Any) -> bool:
    return _canonical_json(left) != _canonical_json(right)


class CascadeEngine:
    """Transactional cascade runner; failed rounds never replace the last snapshot."""

    def __init__(self) -> None:
        self._epoch = 0
        self._snapshot: dict[str, Any] = {}

    @property
    def snapshot(self) -> Mapping[str, Any]:
        return MappingProxyType(copy.deepcopy(self._snapshot))

    @property
    def epoch(self) -> int:
        return self._epoch

    @staticmethod
    def _active(
        uid: str,
        edges: tuple[GraphEdge, ...],
        values: Mapping[str, Any],
        domains: Mapping[str, DomainDescriptor],
    ) -> bool:
        for edge in edges:
            if edge.target != uid:
                continue
            kind = EdgeKind(edge.kind)
            source_value = values.get(edge.source)
            if kind is EdgeKind.GUARD and source_value is not True:
                return False
            if kind is EdgeKind.FALLBACK and source_value is not False:
                return False
            if kind is EdgeKind.MOD_RESIDUE:
                if not _integer(source_value):
                    return False
                domain = domains[edge.domain_id or ""]
                if source_value % domain.modulus != edge.residue:
                    return False
        return True

    def run(
        self,
        plan: CompiledPlan,
        evaluator: Evaluator,
        *,
        external_inputs: Mapping[str, Any] | None = None,
    ) -> CascadeResult:
        if not isinstance(plan, CompiledPlan):
            raise TypeError("plan must be a CompiledPlan")
        if not callable(evaluator):
            raise TypeError("evaluator must be callable")
        supplied = dict(external_inputs or {})
        _json_value(supplied, "$external_inputs")

        node_map = {node.uid: node for node in plan.graph.nodes}
        domains = {domain.domain_id: domain for domain in plan.graph.domains}
        previous = copy.deepcopy(self._snapshot)
        values = copy.deepcopy(self._snapshot)
        executed: list[str] = []
        skipped: set[str] = set()
        iterations_total = 0
        budget_map = dict(plan.iteration_budgets)
        incoming_data: dict[str, list[GraphEdge]] = defaultdict(list)
        for edge in plan.graph.edges:
            if EdgeKind(edge.kind) is EdgeKind.DATA:
                incoming_data[edge.target].append(edge)
        for incoming in incoming_data.values():
            incoming.sort(key=lambda item: item.source)

        for component in plan.components:
            cyclic = component in budget_map
            budget = budget_map.get(component, 1)
            converged = not cyclic
            for _iteration in range(budget):
                iterations_total += 1
                before = {
                    uid: copy.deepcopy(values.get(uid))
                    for uid in component
                }
                candidate = copy.deepcopy(values)
                for uid in component:
                    node = node_map[uid]
                    if not self._active(uid, plan.graph.edges, values, domains):
                        skipped.add(uid)
                        candidate.setdefault(uid, None)
                        continue
                    inputs = {
                        edge.source: copy.deepcopy(values.get(edge.source))
                        for edge in incoming_data.get(uid, ())
                    }
                    result = evaluator(
                        node,
                        MappingProxyType(inputs),
                        MappingProxyType(copy.deepcopy(supplied)),
                    )
                    _json_value(result, f"$.values.{uid}")
                    candidate[uid] = copy.deepcopy(result)
                    if uid not in executed:
                        executed.append(uid)
                values = candidate
                after = {uid: values.get(uid) for uid in component}
                if not cyclic or not _changed(before, after):
                    converged = True
                    break
            if not converged:
                raise CascadeConvergenceError(
                    f"SCC {','.join(component)} did not converge within {budget} iterations"
                )

        invalidated: set[str] = set()
        invalidate_edges: dict[str, list[str]] = defaultdict(list)
        for edge in plan.graph.edges:
            if EdgeKind(edge.kind) is EdgeKind.INVALIDATE:
                invalidate_edges[edge.source].append(edge.target)
        queue: deque[str] = deque()
        for source in sorted(invalidate_edges):
            if source in previous and _changed(previous[source], values.get(source)):
                queue.extend(sorted(invalidate_edges[source]))
        while queue:
            target = queue.popleft()
            if target in invalidated:
                continue
            invalidated.add(target)
            queue.extend(sorted(invalidate_edges.get(target, ())))

        state_hash = hashlib.sha256(_canonical_json(values)).hexdigest()
        next_epoch = self._epoch + 1
        committed = copy.deepcopy(values)
        self._snapshot = committed
        self._epoch = next_epoch
        return CascadeResult(
            epoch=next_epoch,
            graph_hash=plan.graph_hash,
            state_hash=state_hash,
            values=MappingProxyType(copy.deepcopy(committed)),
            executed=tuple(executed),
            skipped=tuple(sorted(skipped)),
            invalidated=tuple(sorted(invalidated)),
            iterations=iterations_total,
        )
