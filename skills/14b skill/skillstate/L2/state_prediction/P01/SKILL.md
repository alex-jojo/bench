# One-Step State Transitions

## Action "A"

- When clicked cell is 1, flip self (evidence: P01-002)
- When clicked cell is 0, flip self (evidence: P01-013)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 1, flip clicked cell (B) and left neighbor (A) (evidence: P01-001, P01-012)
- When clicked cell is 0, flip clicked cell (B) only (evidence: P01-015)

The effect is unknown when no single branch applies.

## Action "C"

- When the clicked cell (C) is 1, flip the clicked cell (C) and its left neighbor (B) (evidence: P01-003, P01-014, P01-016)
- When the clicked cell (C) is 0, flip only the clicked cell (C) (evidence: P01-016)

The effect is unknown when no single branch applies.

### Unresolved

- No transitions explicitly show the effect when the clicked cell is 0 and other neighbors are affected. The rule assumes only C toggles in this case, but unobserved interactions with other neighbors remain open.

## Action "D"

- When clicked cell is 1, flip clicked cell to 0 (evidence: P01-004)
- When clicked cell is 0, flip clicked cell to 1 (evidence: P01-017)

The effect is unknown when no single branch applies.

### Unresolved

- No evidence of neighbor effects in observed transitions for glyph g3 when clicking D. Rule applies only to the clicked cell.

## Action "E"

- When clicked cell is 1, flip E and F (evidence: P01-005, P01-006)
- When clicked cell is 0, flip E only (evidence: P01-018)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in P01-005 and P01-006 suggest different conditions for flipping F, but observed transitions show F is flipped only when E was 1. P01-018's rule is consistent with E=0 cases but doesn't address F in those scenarios.

## Action "F"

- When clicked cell value is 1, flip clicked cell (F) from 1 to 0, leave all other cells unchanged (evidence: P01-007)
- When clicked cell value is 0, flip clicked cell (F) from 0 to 1, leave all other cells unchanged (evidence: P01-019)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell value is 1, flip clicked cell (G) and right neighbor (H) (evidence: P01-008, P01-009)
- When clicked cell value is 0, flip clicked cell (G) only (evidence: P01-020)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked cell is 0 or 1, Flip the clicked cell (index 7) only. No neighbors affected. (evidence: P01-010, P01-021)

The effect is unknown when no single branch applies.

## Action "I"

- When glyph is g1, Toggle the clicked cell's value (0↔1) and leave all other cells unchanged. The clicked cell is position 8 (I). (evidence: P01-011, P01-022)

The effect is unknown when no single branch applies.
