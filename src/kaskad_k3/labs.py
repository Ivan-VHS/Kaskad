"""Bounded Worksheet, Matrix Lab and Plot Studio services for Kaskad.

All arithmetic delegates to the canonical K3 parser/formatter. No formula or
worksheet content is evaluated as Python, Reaper source, or arbitrary code.
"""
from __future__ import annotations

import csv
import io
import json
import os
import re
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Sequence

from . import RADIX, format_k3, parse_k3

WORKSHEET_SCHEMA = "kaskad.kwsheet.v1"
WORKSHEET_ROWS = 20
WORKSHEET_COLUMNS = 12
WORKSHEET_MAX_CELLS = WORKSHEET_ROWS * WORKSHEET_COLUMNS
CELL_TEXT_LIMIT = 128
WORKSHEET_MAX_BYTES = 4 * 1024 * 1024
CSV_MAX_BYTES = 4 * 1024 * 1024
MATRIX_MAX_SIZE = 8
DETERMINANT_MAX_SIZE = 5
PLOT_MIN_POINTS = 2
PLOT_MAX_POINTS = 2000

_CELL_RE = re.compile(r"^([A-L])([1-9]|1[0-9]|20)$", re.IGNORECASE)
_BINARY_RE = re.compile(r"^\s*([A-L](?:[1-9]|1[0-9]|20))\s*([+*-])\s*([A-L](?:[1-9]|1[0-9]|20))\s*$", re.IGNORECASE)
_FUNCTION_RE = re.compile(r"^\s*(SUM|PRODUCT)\s*\(\s*([A-L](?:[1-9]|1[0-9]|20))\s*:\s*([A-L](?:[1-9]|1[0-9]|20))\s*\)\s*$", re.IGNORECASE)


class K3LabError(ValueError):
    """A bounded, user-facing error from a Kaskad math-lab operation."""


def _cell_id(value: str) -> str:
    if not isinstance(value, str) or not _CELL_RE.fullmatch(value.strip()):
        raise K3LabError(f"Invalid cell reference: {value!r}; expected A1–L20.")
    match = _CELL_RE.fullmatch(value.strip())
    assert match is not None
    return f"{match.group(1).upper()}{int(match.group(2))}"


def _cell_coordinates(value: str) -> tuple[int, int]:
    cell = _cell_id(value)
    match = _CELL_RE.fullmatch(cell)
    assert match is not None
    return int(match.group(2)) - 1, ord(match.group(1)) - ord("A")


def _range_cells(first: str, last: str) -> list[str]:
    row_a, col_a = _cell_coordinates(first)
    row_b, col_b = _cell_coordinates(last)
    row_min, row_max = sorted((row_a, row_b))
    col_min, col_max = sorted((col_a, col_b))
    return [
        f"{chr(ord('A') + column)}{row + 1}"
        for row in range(row_min, row_max + 1)
        for column in range(col_min, col_max + 1)
    ]


def _k3_integer(value: str, *, allow_blank: bool = False) -> int:
    if not isinstance(value, str):
        raise K3LabError("K3 cell values must be text.")
    value = value.strip()
    if not value and allow_blank:
        return 0
    if not value:
        raise K3LabError("A numeric K3 value is required.")
    if len(value) > CELL_TEXT_LIMIT:
        raise K3LabError(f"K3 values and formulas are limited to {CELL_TEXT_LIMIT} characters.")
    try:
        return parse_k3(value)
    except (TypeError, ValueError, ArithmeticError) as exc:
        raise K3LabError(f"Invalid canonical K3 value {value!r}: {exc}") from exc


@dataclass
class Worksheet:
    """A 20×12 worksheet containing only bounded K3 source inputs."""
    cells: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.cells, dict):
            raise K3LabError("Worksheet cells must be a mapping.")
        if len(self.cells) > WORKSHEET_MAX_CELLS:
            raise K3LabError(f"Worksheet is limited to {WORKSHEET_MAX_CELLS} cells.")
        normalized: dict[str, str] = {}
        for key, value in self.cells.items():
            cell = _cell_id(key)
            if not isinstance(value, str):
                raise K3LabError(f"Cell {cell} must contain text.")
            if len(value) > CELL_TEXT_LIMIT:
                raise K3LabError(f"Cell {cell} exceeds the {CELL_TEXT_LIMIT}-character limit.")
            if value.strip():
                normalized[cell] = value.strip()
        self.cells = normalized

    def set_cell(self, address: str, value: str) -> None:
        cell = _cell_id(address)
        if not isinstance(value, str):
            raise K3LabError("Cell input must be text.")
        value = value.strip()
        if len(value) > CELL_TEXT_LIMIT:
            raise K3LabError(f"Cell {cell} exceeds the {CELL_TEXT_LIMIT}-character limit.")
        previous = self.cells.get(cell)
        if not value:
            self.cells.pop(cell, None)
        else:
            self.cells[cell] = value
        # Validation is transactional: a rejected formula never poisons the sheet.
        try:
            self.evaluate_all()
        except K3LabError:
            if previous is None:
                self.cells.pop(cell, None)
            else:
                self.cells[cell] = previous
            raise

    def source(self, address: str) -> str:
        return self.cells.get(_cell_id(address), "")

    def _evaluate(self, address: str, visiting: set[str], cache: dict[str, int]) -> int:
        cell = _cell_id(address)
        if cell in cache:
            return cache[cell]
        if cell in visiting:
            raise K3LabError(f"Circular formula reference detected at {cell}.")
        source = self.cells.get(cell, "")
        if not source:
            cache[cell] = 0
            return 0
        if not source.startswith("="):
            value = _k3_integer(source)
            cache[cell] = value
            return value

        expression = source[1:].strip()
        if not expression or len(expression) > CELL_TEXT_LIMIT - 1:
            raise K3LabError(f"Formula in {cell} is empty or too long.")

        visiting.add(cell)
        try:
            function_match = _FUNCTION_RE.fullmatch(expression)
            if function_match:
                operation, first, last = function_match.groups()
                values = [self._evaluate(item, visiting, cache) for item in _range_cells(first, last)]
                value = sum(values) if operation.upper() == "SUM" else _product(values)
            else:
                binary_match = _BINARY_RE.fullmatch(expression)
                if binary_match:
                    first, operator, last = binary_match.groups()
                    left = self._evaluate(first, visiting, cache)
                    right = self._evaluate(last, visiting, cache)
                    if operator == "+":
                        value = left + right
                    elif operator == "-":
                        value = left - right
                    else:
                        value = left * right
                else:
                    reference = _CELL_RE.fullmatch(expression)
                    if not reference:
                        raise K3LabError(
                            f"Unsupported formula in {cell}. Allowed forms: =A1, =A1+B1, "
                            "=A1-B1, =A1*B1, =SUM(A1:B4), =PRODUCT(A1:B4)."
                        )
                    value = self._evaluate(expression, visiting, cache)
        finally:
            visiting.remove(cell)
        cache[cell] = value
        return value

    def evaluate_cell(self, address: str) -> str:
        cell = _cell_id(address)
        return format_k3(self._evaluate(cell, set(), {}))

    def evaluate_all(self) -> dict[str, str]:
        cache: dict[str, int] = {}
        results: dict[str, str] = {}
        for row in range(1, WORKSHEET_ROWS + 1):
            for column in range(WORKSHEET_COLUMNS):
                address = f"{chr(ord('A') + column)}{row}"
                if address in self.cells:
                    results[address] = format_k3(self._evaluate(address, set(), cache))
        return results

    def to_document(self) -> dict[str, object]:
        self.evaluate_all()
        return {
            "schema": WORKSHEET_SCHEMA,
            "version": 1,
            "rows": WORKSHEET_ROWS,
            "columns": WORKSHEET_COLUMNS,
            "cells": dict(sorted(self.cells.items())),
        }

    @classmethod
    def from_document(cls, payload: object) -> "Worksheet":
        if not isinstance(payload, dict):
            raise K3LabError("Worksheet document must be a JSON object.")
        if payload.get("schema") != WORKSHEET_SCHEMA or payload.get("version") != 1:
            raise K3LabError("Unsupported worksheet schema or version.")
        if payload.get("rows") != WORKSHEET_ROWS or payload.get("columns") != WORKSHEET_COLUMNS:
            raise K3LabError("Worksheet dimensions do not match the v1 contract.")
        cells = payload.get("cells")
        if not isinstance(cells, dict):
            raise K3LabError("Worksheet cells must be an object.")
        worksheet = cls(cells)
        worksheet.evaluate_all()
        return worksheet


def _product(values: Iterable[int]) -> int:
    result = 1
    for value in values:
        result *= value
    return result


def save_worksheet(worksheet: Worksheet, path: str | Path) -> None:
    """Atomically write a validated .kwsheet.json document."""
    if not isinstance(worksheet, Worksheet):
        raise K3LabError("Expected a Worksheet instance.")
    payload = json.dumps(worksheet.to_document(), ensure_ascii=False, indent=2) + "\n"
    encoded = payload.encode("utf-8")
    if len(encoded) > WORKSHEET_MAX_BYTES:
        raise K3LabError("Worksheet exceeds the 4 MiB storage limit.")
    destination = Path(path)
    temporary: Path | None = None
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="wb", prefix=f".{destination.name}.", suffix=".tmp",
            dir=destination.parent, delete=False,
        ) as stream:
            temporary = Path(stream.name)
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, destination)
    except OSError as exc:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        raise K3LabError(f"Could not save worksheet atomically: {exc}") from exc


def load_worksheet(path: str | Path) -> Worksheet:
    source = Path(path)
    try:
        raw = source.read_bytes()
    except OSError as exc:
        raise K3LabError(f"Could not read worksheet: {exc}") from exc
    if len(raw) > WORKSHEET_MAX_BYTES:
        raise K3LabError("Worksheet exceeds the 4 MiB storage limit.")
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise K3LabError(f"Worksheet is not valid UTF-8 JSON: {exc}") from exc
    return Worksheet.from_document(payload)


def import_csv(text: str) -> Worksheet:
    if not isinstance(text, str):
        raise K3LabError("CSV import input must be text.")
    encoded = text.encode("utf-8")
    if len(encoded) > CSV_MAX_BYTES:
        raise K3LabError("CSV import is limited to 4 MiB.")
    try:
        rows = list(csv.reader(io.StringIO(text, newline="")))
    except csv.Error as exc:
        raise K3LabError(f"Invalid CSV input: {exc}") from exc
    if len(rows) > WORKSHEET_ROWS:
        raise K3LabError(f"CSV import is limited to {WORKSHEET_ROWS} rows.")
    cells: dict[str, str] = {}
    for row_index, row in enumerate(rows):
        if len(row) > WORKSHEET_COLUMNS:
            raise K3LabError(f"CSV row {row_index + 1} exceeds {WORKSHEET_COLUMNS} columns.")
        for column_index, value in enumerate(row):
            if len(value) > CELL_TEXT_LIMIT:
                raise K3LabError(f"CSV cell at row {row_index + 1} exceeds the cell length limit.")
            if value.strip():
                address = f"{chr(ord('A') + column_index)}{row_index + 1}"
                cells[address] = value.strip()
    worksheet = Worksheet(cells)
    worksheet.evaluate_all()
    return worksheet


def export_csv(worksheet: Worksheet) -> str:
    if not isinstance(worksheet, Worksheet):
        raise K3LabError("Expected a Worksheet instance.")
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    for row_index in range(WORKSHEET_ROWS):
        row = []
        for column_index in range(WORKSHEET_COLUMNS):
            address = f"{chr(ord('A') + column_index)}{row_index + 1}"
            row.append(worksheet.source(address))
        writer.writerow(row)
    value = output.getvalue()
    if len(value.encode("utf-8")) > CSV_MAX_BYTES:
        raise K3LabError("CSV export exceeds 4 MiB.")
    return value


def _matrix_integers(matrix: Sequence[Sequence[str]]) -> list[list[int]]:
    if not isinstance(matrix, (list, tuple)) or not matrix:
        raise K3LabError("Matrix must contain at least one row.")
    if len(matrix) > MATRIX_MAX_SIZE:
        raise K3LabError(f"Matrix is limited to {MATRIX_MAX_SIZE} rows.")
    width = len(matrix[0]) if isinstance(matrix[0], (list, tuple)) else 0
    if width < 1 or width > MATRIX_MAX_SIZE:
        raise K3LabError(f"Matrix is limited to {MATRIX_MAX_SIZE} columns.")
    if any(not isinstance(row, (list, tuple)) or len(row) != width for row in matrix):
        raise K3LabError("Matrix rows must have equal lengths.")
    return [[_k3_integer(str(value)) for value in row] for row in matrix]


def matrix_add(left: Sequence[Sequence[str]], right: Sequence[Sequence[str]]) -> list[list[str]]:
    a, b = _matrix_integers(left), _matrix_integers(right)
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise K3LabError("Matrix addition requires equal dimensions.")
    return [[format_k3(x + y) for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]


def matrix_multiply(left: Sequence[Sequence[str]], right: Sequence[Sequence[str]]) -> list[list[str]]:
    a, b = _matrix_integers(left), _matrix_integers(right)
    if len(a[0]) != len(b):
        raise K3LabError("Matrix multiplication requires left columns = right rows.")
    columns = list(zip(*b))
    return [
        [format_k3(sum(x * y for x, y in zip(row, column))) for column in columns]
        for row in a
    ]


def matrix_transpose(matrix: Sequence[Sequence[str]]) -> list[list[str]]:
    values = _matrix_integers(matrix)
    return [[format_k3(value) for value in row] for row in zip(*values)]


def _determinant(values: list[list[int]]) -> int:
    size = len(values)
    if size == 1:
        return values[0][0]
    if size == 2:
        return values[0][0] * values[1][1] - values[0][1] * values[1][0]
    total = 0
    for column, value in enumerate(values[0]):
        minor = [row[:column] + row[column + 1:] for row in values[1:]]
        total += (-1 if column % 2 else 1) * value * _determinant(minor)
    return total


def matrix_determinant(matrix: Sequence[Sequence[str]]) -> str:
    values = _matrix_integers(matrix)
    if len(values) != len(values[0]):
        raise K3LabError("Determinant requires a square matrix.")
    if len(values) > DETERMINANT_MAX_SIZE:
        raise K3LabError(f"Determinant is limited to square matrices up to {DETERMINANT_MAX_SIZE}×{DETERMINANT_MAX_SIZE}.")
    return format_k3(_determinant(values))


@dataclass(frozen=True)
class PlotPoint:
    index: int
    source_value: str
    exact_value: int


def build_plot_points(values: Sequence[str]) -> tuple[PlotPoint, ...]:
    if not isinstance(values, (list, tuple)) or not PLOT_MIN_POINTS <= len(values) <= PLOT_MAX_POINTS:
        raise K3LabError(f"Plot Studio requires {PLOT_MIN_POINTS}–{PLOT_MAX_POINTS} K3 values.")
    points: list[PlotPoint] = []
    for index, source in enumerate(values):
        value = _k3_integer(source)
        points.append(PlotPoint(index=index, source_value=source.strip(), exact_value=value))
    return tuple(points)


__all__ = [
    "CELL_TEXT_LIMIT", "CSV_MAX_BYTES", "DETERMINANT_MAX_SIZE", "K3LabError",
    "MATRIX_MAX_SIZE", "PLOT_MAX_POINTS", "PLOT_MIN_POINTS", "WORKSHEET_COLUMNS",
    "WORKSHEET_MAX_BYTES", "WORKSHEET_ROWS", "WORKSHEET_SCHEMA", "PlotPoint",
    "Worksheet", "build_plot_points", "export_csv", "import_csv", "load_worksheet",
    "matrix_add", "matrix_determinant", "matrix_multiply", "matrix_transpose",
    "save_worksheet",
]
