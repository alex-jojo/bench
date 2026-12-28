# One-Step State Transitions

## Action "A"

- When original_value == 1, clicked_update = 0; neighbors remain unchanged (evidence: P10-001)
- When original_value == 0, clicked_update = 1; neighbors remain unchanged (evidence: P10-014)

The effect is unknown when no single branch applies.

## Action "B"

- When action is 'B' and glyph is 'g1', Toggle the value of cell B (0→1 or 1→0), and no neighbors are affected. (evidence: P10-003, P10-016)

The effect is unknown when no single branch applies.

## Action "C"

- When glyph is 'g3' and clicked cell is 1, clicked cell becomes 0, left neighbor becomes 0 (evidence: P10-002)
- When glyph is 'g3' and clicked cell is 0, clicked cell becomes 1, left neighbor becomes 1 (evidence: P10-015)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in P10-004 and P10-017 suggest inconsistent behavior for 'g3' when cell is 1 or 0. These claims are set aside in favor of observed transitions from P10-002 and P10-015.

## Action "D"

- When glyph is g1 and the original value of D is 0, D becomes 1, other cells unchanged (evidence: P10-018)
- When glyph is g1 and the original value of D is 1, D becomes 0, other cells unchanged (evidence: P10-018)

The effect is unknown when no single branch applies.

## Action "E"

- When clicked_cell_value == 0, clicked_cell becomes 1; all other cells remain unchanged. (evidence: P10-019)
- When clicked_cell_value == 1, clicked_cell becomes 0; right neighbor (F) becomes 1; all other cells remain unchanged. (evidence: P10-006, P10-007)

The effect is unknown when no single branch applies.

## Action "F"

- When glyph is 'g2' and (before is '1'), state changes at path '/colors/5' from '1' to '0'; no other changes (evidence: P10-008)
- When glyph is 'g2' and (before is '0'), state changes at path '/colors/5' from '0' to '1'; no other changes (evidence: P10-020)

The effect is unknown when no single branch applies.

## Action "G"

- When glyph is 'g2', clicked_update = 1 - original_value_of_G; neighbor_update = 1 - original_value_of_H; next_state = [original_values except G and H are replaced by clicked_update and neighbor_update] (evidence: P10-009, P10-021)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in buckets P10-010 and P10-022 suggest inconsistent effects when the clicked cell is 1 or 0. These conflicts are resolved by prioritizing the transitions observed in P10-009 and P10-021, which consistently show both G and H being toggled regardless of their initial state.

## Action "H"

- When H is clicked (glyph g1), Flip H's value and set its right neighbor (I) to 1. (evidence: P10-012, P10-024)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for H (g1) flips its value and sets I to 1, but the first bucket's transitions do not mention I. This may indicate an ambiguity in the training data, as the effect on I is only observed when H is 0.

## Action "I"

- When clicked_cell_value == 1, clicked_cell_value becomes 0, left_neighbor_value becomes 0 (evidence: P10-011)
- When clicked_cell_value == 0, clicked_cell_value becomes 1, left_neighbor_value becomes 1 (evidence: P10-023)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for 'I' when clicked_cell_value == 1 (P10-011 vs P10-013) and when clicked_cell_value == 0 (P10-023 vs P10-025) are resolved by prioritizing transitions that consistently modify both the clicked cell and its left neighbor.
- The rule for 'I' with glyph 'g3' is derived from the consistent application of modifying the clicked cell and its left neighbor based on the cell's initial value, as observed in the training triples.
