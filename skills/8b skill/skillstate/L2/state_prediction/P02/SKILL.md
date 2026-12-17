# One-Step State Transitions

## Action "A"

- When A == 1, A becomes 0, D toggles (evidence: P02-001, P02-002)
- When A == 0, A becomes 1 (evidence: P02-014)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked_cell_value == 0, flip cell B (index 1) to 1; no changes to other cells (evidence: P02-015)
- When clicked_cell_value == 1, flip cell B (index 1) to 0; flip cell C (index 2) (evidence: P02-003, P02-004)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for B (g3) depends on the initial state of the clicked cell. When the clicked cell is 0, it becomes 1 with no changes to neighbors. When the clicked cell is 1, it becomes 0 and the right neighbor (C) is flipped. This rule is supported by all observed transitions, including cases where B was 0 and 1.

## Action "C"

- When button C (g2) is clicked, clicked_update: flip the value of cell C (index 2 in state_order). No other cells are affected. (evidence: P02-005, P02-016)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertain case where C=1 but action does not trigger flip (bucket P02-016).

## Action "D"

- When button D is clicked, clicked_update: flip the value of D; all other cells remain unchanged (evidence: P02-006, P02-017)

The effect is unknown when no single branch applies.

## Action "E"

- When button E is clicked, flip the value of E and leave all other cells unchanged (evidence: P02-007, P02-018)

The effect is unknown when no single branch applies.

## Action "F"

- When clicked_value == 0, clicked_update = 1; neighbor_update = {'I': 0} (no change) (evidence: P02-019)
- When clicked_value == 1, clicked_update = 0; neighbor_update = {'I': 1 - original_I_value} (evidence: P02-008, P02-009)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for g1 cells when clicked_value == 1 includes toggling I, but the general g1 rule in P02-019 conflicts with specific F rules. Resolved by prioritizing observed transitions over L1 claims.

## Action "G"

- When original_value_of_G == 1, flip G and flip H (evidence: P02-010, P02-011, P02-020)
- When original_value_of_G == 0, flip G only (evidence: P02-020)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked_cell_value is 0, clicked_update becomes 1; all other cells remain unchanged (evidence: P02-012, P02-021)
- When clicked_cell_value is 1, clicked_update becomes 0; all other cells remain unchanged (evidence: P02-012, P02-021)

The effect is unknown when no single branch applies.

## Action "I"

- When clicked_cell_value == 0, clicked_update = 1; other_cells_unchanged (evidence: P02-013, P02-022)
- When clicked_cell_value == 1, clicked_update = 0; other_cells_unchanged (evidence: P02-013, P02-022)

The effect is unknown when no single branch applies.
