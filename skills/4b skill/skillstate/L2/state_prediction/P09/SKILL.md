# One-Step State Transitions

## Action "A"

- When glyph is 'g2', toggle the value of cell A (index 0), leaving all other cells unchanged (evidence: P09-001, P09-013)

The effect is unknown when no single branch applies.

## Action "B"

- When button B (glyph g3) is clicked, Flip the value of button B (0→1 or 1→0). No changes to other cells. (evidence: P09-002, P09-016)

The effect is unknown when no single branch applies.

## Action "C"

- When glyph is 'g2', flip the clicked cell and its left neighbor (evidence: P09-014, P09-015)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P09-015 and P09-020 when the clicked cell has glyph 'g2' and value 0. Recorded transitions in P09-015 take precedence over the L1 claim in P09-020.

## Action "D"

- When glyph is 'g1' and clicked cell is 1, clicked cell (D) flips to 0, right neighbor (E) and down neighbor (G) are set to 0 (evidence: P09-003, P09-021, P09-022)
- When glyph is 'g1' and clicked cell is 0, clicked cell (D) flips to 1, right neighbor (E) is set to 0, down neighbor (G) is set to 0 if it was 1 before (evidence: P09-021, P09-022, P09-023)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in P09-003 and P09-021 about the effect on F (right_right neighbor).

## Action "E"

- When glyph is 'g1' and clicked_cell_value is 1, clicked_cell_value becomes 0; if right_neighbor_value is 1, right_neighbor_value becomes 0 (evidence: P09-007, P09-026)
- When glyph is 'g1' and clicked_cell_value is 0, clicked_cell_value becomes 1; if right_neighbor_value is 1, right_neighbor_value becomes 0; if down_right_neighbor_value is 1, down_right_neighbor_value becomes 0 (evidence: P09-025, P09-028)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist between P09-025 and P09-026 regarding the effect of E=0 on H (down_right_neighbor). The observed transitions in P09-025 show H flips when E=0 and H=1, but P09-026 does not mention H. This discrepancy is resolved by the explicit inclusion of H in P09-028's rule, which aligns with the cross_feedback counterexamples.

## Action "F"

- When clicked_cell_value == '1', clicked_cell_value becomes '0'; up_neighbor_value == '0' ? up_neighbor_value becomes '1' : up_neighbor_value remains; left_neighbor_value == '0' ? left_neighbor_value becomes '1' : left_neighbor_value remains (evidence: P09-009, P09-017, P09-018)
- When clicked_cell_value == '0', clicked_cell_value becomes '1'; up_neighbor_value == '0' ? up_neighbor_value becomes '1' : up_neighbor_value remains; left_neighbor_value == '0' ? left_neighbor_value becomes '1' : left_neighbor_value remains (evidence: P09-018, P09-019, P09-027, P09-029, P09-031)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist when the clicked cell is '1' and its up or left neighbors are '0', as described in P09-017 and P09-018. The observed transitions in P09-017 (flipping up and left neighbors) and P09-009 (no neighbor changes) are reconciled by the rule that only up and left neighbors are flipped if their original value is '0'.

## Action "G"

- When clicked_cell_glyph == 'g3', toggle clicked_cell_value (evidence: P09-010, P09-032)

The effect is unknown when no single branch applies.

## Action "H"

- When glyph is 'g3', Toggle the value of H (0 becomes 1, 1 becomes 0). No neighbors are affected. (evidence: P09-011, P09-033)

The effect is unknown when no single branch applies.

## Action "I"

- When button 'I' (glyph 'g1') is clicked, Flip the value of the clicked cell (I) from 0 to 1 or 1 to 0. No neighbors are affected. (evidence: P09-012, P09-034)

The effect is unknown when no single branch applies.
