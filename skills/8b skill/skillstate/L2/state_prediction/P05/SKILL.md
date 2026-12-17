# One-Step State Transitions

## Action "A"

- When clicked_cell_value == 0, clicked_update = 1; other cells unchanged (evidence: P05-014)
- When clicked_cell_value == 1, clicked_update = 0; other cells unchanged (evidence: P05-014)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for glyph g2 (button A) appears to flip the clicked cell's value regardless of its initial state, as evidenced by transitions where both 0→1 and 1→0 changes occur. However, the first bucket's claim that the rule applies only when the cell is 1 conflicts with this. The observed transitions in P05-014 show both cases, so the correct rule is a general toggle. The first bucket's restriction to 1→0 is inconsistent with the full training data.

## Action "B"

- When button 'B' is clicked, flip the clicked cell (B) and the cell directly below it (E). All other cells remain unchanged. (evidence: P05-002, P05-003, P05-016)

The effect is unknown when no single branch applies.

## Action "C"

- When button C is clicked, Flip the value of cell C (position 2). All other cells remain unchanged. (evidence: P05-004, P05-017)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked_cell_value == 1, clicked_update: flip; neighbor_update: flip (evidence: P05-005, P05-006)
- When clicked_cell_value == 0, clicked_update: flip; neighbor_update: lookup_table[0][neighbor_value] (evidence: P05-019)

The effect is unknown when no single branch applies.

### Unresolved

- The lookup_table entries for (clicked_cell_value, neighbor_value) when clicked_cell_value == 0 are not fully specified in the training data.

## Action "E"

- When button E is clicked, flip the clicked cell (E) and its right neighbor (F) regardless of their original values. All other cells remain unchanged. (evidence: P05-008, P05-020, P05-021)

The effect is unknown when no single branch applies.

### Unresolved

- The exact neighbor_table_00_01_10_11 mapping for (clicked, neighbor) pairs is not fully specified in the evidence. The rule assumes universal flipping for E and F, but the precise transition logic for all combinations (00, 01, 10, 11) remains ambiguous without explicit neighbor_table entries.

## Action "F"

- When button F is clicked, flip the clicked cell (F) and the cell directly below it (I). All other cells remain unchanged. (evidence: P05-009, P05-010, P05-022, P05-023)

The effect is unknown when no single branch applies.

## Action "G"

- When action is G, clicked_update for G is flipped. All other cells remain unchanged. (evidence: P05-024)

The effect is unknown when no single branch applies.

## Action "H"

- When button is H (glyph g1), toggle the clicked cell's value (0→1 or 1→0), leave all other cells unchanged (evidence: P05-012, P05-025)

The effect is unknown when no single branch applies.

## Action "I"

- When button 'I' has glyph 'g3', flip the value of cell 'I' (position 8) and leave all other cells unchanged (evidence: P05-013, P05-026)

The effect is unknown when no single branch applies.
