# DAK deterministic fixed-tick arithmetic v1

**Research role:** Kaskad — exact finite arithmetic, proof obligations and reproducible boundary experiments.  
**Runtime owners:** DAK / HopeYouRise / Potreby.  
**Reference rate:** 60 simulation ticks per second.

## Exact time conversion

Wall-clock elapsed time is an input to the host accumulator, never an authoritative simulation timestamp. For a rate (f=60), the accumulator stores a remainder (r) in the half-open interval ([0,10^9)).

For elapsed nanoseconds (e):

[
q = leftlfloorrac{e f + r}{10^9}ightfloor,qquad
r' = (e f + r)mod 10^9
]

The simulation advances by exactly (q) integer ticks and retains (r'). No floating-point conversion is required. The same ordered elapsed intervals produce the same tick count and remainder, provided the host uses the same integer overflow policy and does not silently drop backlog.

## Overflow-safe decomposition

Avoid calculating (e f) in a narrow integer. Split elapsed time into whole seconds and a sub-second remainder:

[
s=lfloor e/10^9floor,quad u=emod10^9
]
[
q=60s+lfloor(60u+r)/10^9floor
]
[
r'=(60u+r)mod10^9
]

The implementation must still check that (60s) and the final tick count fit their output type. A bounded frame-work budget may defer backlog, but it must preserve it explicitly; clipping accumulated time changes simulation semantics and must be recorded as a distinct policy event.

## Invariants and proof obligations

1. (0 le r < 10^9) before and after every update.
2. (e f+r = q10^9+r') exactly.
3. Splitting one interval into adjacent intervals preserves total ticks and the final remainder, absent an explicit pause/reset.
4. Tick IDs are monotonic and never inferred from render-frame count.
5. Presentation interpolation never mutates authoritative state.
6. Suspend/resume is an explicit lifecycle discontinuity; elapsed wall time while suspended is not automatically converted into simulation ticks.

## Finite test vectors

| elapsed ns | initial remainder | ticks | final remainder |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 16,666,666 | 0 | 0 | 999,999,960 |
| 16,666,667 | 0 | 1 | 20 |
| 1,000,000,000 | 0 | 60 | 0 |
| 500,000,000 | 0 | 30 | 0 |
| 500,000,000 | 0 | 30 | 0 |

The adjacent half-second rows compose to 60 ticks with a zero remainder. Tests should also cover maximum elapsed values, multiplication overflow, backlog retention, paused sessions and arbitrary chunk partitions.

## Evidence boundary

These equations and finite vectors are mathematical/reference evidence. They do not prove that a particular host clock is monotonic, that a kernel scheduler meets a deadline, or that hardware timing is qualified. Such claims require provider-specific measurements and test receipts.
