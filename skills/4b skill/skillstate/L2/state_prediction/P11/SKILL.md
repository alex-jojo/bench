# One-Step State Transitions

## Action "A"

- When clicked_cell_value == 1, clicked_cell_value becomes 0, right_neighbor_value becomes 1 if right_neighbor_value == 0 (evidence: P11-001, P11-002)
- When clicked_cell_value == 0, clicked_cell_value becomes 1, right_neighbor_value becomes 0 (evidence: P11-014)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P11-014 and P11-015 regarding the effect of glyph 'g3' when clicked cell is 0. P11-015 claims no neighbor changes, but P11-014 shows right neighbor becomes 0. The correct rule is derived from the observed transitions in P11-014, as it aligns with the neighbor_table logic.

## Action "B"

- When button B (glyph g1) is clicked, toggle B's value (0→1, 1→0), and apply neighbor_table_00_01_10_11 to flip A and D based on the clicked cell's original value (00, 01, 10, 11). If the clicked cell is 0, A and D are flipped according to 00, 01, 10, 11. If the clicked cell is 1, only D is flipped according to 10, 11. (evidence: P11-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P11-003 and P11-016: P11-003 describes flipping A and D based on neighbor_table, while P11-016 states B toggles independently. Observed transitions in P11-003 show E is flipped when B=1, which contradicts P11-016's rule. The correct rule must reconcile these, but the data is ambiguous.

## Action "C"

- When glyph == 'g2' and value == 1, clicked_update: 0, stencil: none (evidence: P11-005)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for 'g2' when the cell is 0 is not fully specified, as the second bucket's rule (P11-017) suggests a different behavior for the down-left neighbor when the clicked cell is 1, but this conflicts with the first bucket's rule (P11-005) which states no neighbors are affected. The observed transitions in P11-005 show no neighbor changes when the cell is 'g2' and value 1, while P11-017's transitions imply neighbor changes under certain conditions. This conflict remains unresolved.

## Action "D"

- When action is D (glyph g2), Flip the clicked cell (D) regardless of its original value. No neighbors are affected due to the self stencil. (evidence: P11-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting bucket P11-018 claims the flip only occurs when the cell is 0, but this contradicts the observed transitions in P11-006 where flipping occurs regardless of the cell's original value. The counterexample in cross_feedback confirms that the universal flip rule (P11-006) is correct, so P11-018's claim is invalid.

## Action "E"

- When glyph is 'g2' and cell is 1, cell becomes 0, neighbors are updated based on stencil (evidence: P11-007)
- When glyph is 'g2' and cell is 0, cell becomes 1, neighbors remain unchanged (evidence: P11-019)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P11-007 and P11-019: when glyph 'g2' is clicked, the cell's value flips (0→1 or 1→0), but P11-019 claims neighbors remain unchanged when cell is 0, while P11-007 does not mention neighbors. This discrepancy suggests the stencil rules may differ based on the cell's original value, which contradicts the 'same glyph shares a transition rule' principle. The correct rule must reconcile these observations by applying the flip to the cell and using the stencil for neighbors, but the exact stencil behavior is ambiguous.

## Action "F"

- When glyph is 'g1' and clicked cell is 1, cell F is flipped to 0, neighbor E is set to 0, neighbor I is set to 0 (evidence: P11-008, P11-009)
- When glyph is 'g1' and clicked cell is 0, cell F is flipped to 1, neighbor E is set to 0, neighbor I is set to 0 (evidence: P11-008, P11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions between P11-008 and P11-020 regarding neighbor E and I when glyph is 'g1' and cell F is 0. Training data shows E and I set to 0 in P11-008 but to 1 in P11-020. This discrepancy indicates uncertainty in the rule's exact behavior for these cases.

## Action "G"

- When glyph is 'g1' and clicked cell is 0, clicked cell (G) is flipped to 1, and right neighbor (H) is updated to 1 if it was 1 before the click, otherwise remains 0. (evidence: P11-022)
- When glyph is 'g1' and clicked cell is 1, clicked cell (G) is flipped to 0, and no changes to neighbors. (evidence: P11-010)

The effect is unknown when no single branch applies.

## Action "H"

- When glyph is 'g3' and clicked cell is 1, clicked cell flips to 0; right neighbor flips to 1 if it was 0, remains 1 if it was 1 (evidence: P11-011)
- When glyph is 'g3' and clicked cell is 0, clicked cell flips to 1; right neighbor flips to 1 if it was 0, remains 0 if it was 1 (evidence: P11-011, P11-023)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P11-012 and P11-011 regarding neighbor effects.
- Inconsistent behavior in P11-024 where neighbor is set to 0 but examples show it changes to 1.

## Action "I"

- When glyph == 'g3', toggle the clicked cell's value (0→1, 1→0), leave all other cells unchanged (evidence: P11-013, P11-025)

The effect is unknown when no single branch applies.
