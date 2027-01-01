# Rift Warden — finite timing model v1

**Status:** exact arithmetic note derived from the DAK C11 rule constants. It is not a proof of difficulty, balance or player success rate.

## Declared periods

| Mechanism | Period | Time at 60 Hz |
|---|---:|---:|
| Beat phase | 48 ticks | 0.8 s |
| Warden counterattack | 36 ticks | 0.6 s |
| Warden vulnerability phase | 96 ticks | 1.6 s |
| Combined period of these three schedules | lcm(48, 36, 96) = 288 ticks | 4.8 s |

The 288-tick repeat applies to the discrete beat/attack/phase schedule only. The seeded orbital angles use their own rates and are not asserted to repeat every 288 ticks.

## Exact beat and angle windows

- The beat phase is `tick mod 48`.
- The inclusive pulse window is phases 0, 1, 2, 3 and 45, 46, 47: 7 of 48 ticks, or (7/48 = 14.5833\ldots\%).
- A Warden hit requires angular distance no greater than 2,600 Q16-turn units.
- A player counterattack contact check uses angular distance no greater than 1,800 Q16-turn units.
- The full angular turn is 65,536 units. The nominal symmetric hit window spans 5,201 integer angle values if the tolerance endpoints are included.
- The post-pulse Solid/Echo state must equal the current Warden vulnerability phase.

The angular and beat conditions are coupled to a player-controlled orbit; multiplying their marginal fractions is not a measured hit probability.

## Six-seal timing example

The boss starts with six seals, and each valid phase-locked pulse removes at most one. Once the first valid strike has landed, five further beat intervals separate the sixth strike: 5 × 48 = 240 ticks (4.0 seconds). If a demonstration schedule deliberately waits for the first full 48-tick boundary after tick zero, the sixth event is at tick 288 (4.8 seconds from tick zero). The simulation also accepts the other beat-window ticks, so 288 ticks is an example schedule, not a universal lower bound or a guaranteed completion time. Orbital alignment, charge/release timing, attack avoidance and survival can extend the encounter.

## Reproducible finite checks

1. Enumerate all 48 beat phases and assert exactly seven allowed phases.
2. Enumerate all 65,536 angular offsets and count offsets satisfying (|d|≤2600) and (|d|≤1800).
3. Check schedule congruences over ticks 0..287; verify that each period returns to phase zero at tick 288.
4. Check boss phase transitions at 96-tick boundaries.
5. Test the C11 reference vectors for attack cadence, shield behavior and six-seal victory.

Do not claim a formal theorem or balance guarantee from finite enumeration alone. Record the assumptions, integer endpoint convention and source revision with every result.
