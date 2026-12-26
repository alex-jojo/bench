# One-Step State Transitions

## Action "A"

- When original value of A is 1, flip A and D (evidence: P02-001, P02-002)
- When original value of A is 0, flip A (evidence: P02-014)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 1, flip clicked cell (B) and its right neighbor (C) (evidence: P02-003, P02-004)
- When clicked cell is 0, flip clicked cell (B) only (evidence: P02-015)

The effect is unknown when no single branch applies.

## Action "C"

- When clicked cell is 0 or 1, flip the clicked cell (index 2) only, with no neighbor changes (evidence: P02-016)
- When clicked cell is 1, flip the clicked cell (index 2) only, with no neighbor changes (evidence: P02-005)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell value is 1, flip clicked cell to 0 (evidence: P02-006)
- When clicked cell value is 0, flip clicked cell to 1 (evidence: P02-017)

The effect is unknown when no single branch applies.

## Action "E"

- When glyph is g2, flip the clicked cell (self) (evidence: P02-007, P02-018)

The effect is unknown when no single branch applies.

## Action "F"

- When the clicked cell (F) is 1, {"changes":[{"after":"0","before":"1","op":"changed","path":"/colors/5"},{"after":"0","before":"1","op":"changed","path":"/colors/8"}],"compared":true,"kind":"state_diff"} (evidence: P02-008, P02-009)
- When the clicked cell (F) is 0, {"changes":[{"after":"1","before":"0","op":"changed","path":"/colors/5"}],"compared":true,"kind":"state_diff"} (evidence: P02-019)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell value is 1, flip clicked cell (G) and its right neighbor (H) (evidence: P02-010, P02-011)
- When clicked cell value is 0, flip clicked cell (G) only (evidence: P02-020)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked cell is 1, flip the clicked cell (evidence: P02-012)
- When clicked cell is 0, flip the clicked cell (evidence: P02-021)

The effect is unknown when no single branch applies.

## Action "I"

- When clicked cell is 0 or 1, Flip the value of cell I (position 8) only. No neighbors are affected. (evidence: P02-022)

The effect is unknown when no single branch applies.
