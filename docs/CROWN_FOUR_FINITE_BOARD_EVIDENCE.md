# CROWN//FOUR finite-board evidence

This note records a single 5×5 puzzle certificate. It distinguishes a finite
computation from a universal mathematical theorem.

## Indexing

Rows count from rank 5 to rank 1; columns count from file A to file E.
The mapping is (i=5r+c). Thus A5 is 0, E5 is 4, A4 is 5 and E1 is 24.

## Four-move line

| Player move | Coordinate move | Forced dark reply |
|---|---|---|
| 1 | C4–E4 | A5–B5 |
| 2 | C2–C4 | B5–A5 |
| 3 | C4–A4 (check) | A5–B5 |
| 4 | E4–B4 (mate) | — |

## Terminal certificate

Dark King is on B5. White Tower B4 attacks it along the B-file.
Its adjacent escape destinations are A5, C5, A4, B4 and C4:
A5 is attacked by the A4 tower; C5 is controlled by the D5 King; A4 and B4
are occupied by white towers and each is protected by the other tower; C4 is
attacked by the B4 tower. The dark side has no legal move in this final position.

This is evidence for this specific authored puzzle only. It is not a theorem
about arbitrary chess positions, a complete 5×5 chess game, or a general
mating strategy. The DAK C++ test remains responsible for executing legal move,
check and checkmate code against the same position.
