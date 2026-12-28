# One-Step State Transitions

## Action "A"

- When cell is 'g2' and value is 1, flip the clicked cell to 0 and set the right neighbor to 0 (evidence: P07-001)
- When cell is 'g2' and value is 0, flip the clicked cell to 1, no neighbor changes (evidence: P07-014)

The effect is unknown when no single branch applies.

## Action "B"

- When glyph is 'g3', flip the clicked cell and its left neighbor regardless of the cell's value. The right neighbor is not affected. The left neighbor's value is flipped based on the original state of the clicked cell and the neighbor's original value. (evidence: P07-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules P07-012 and P07-013 suggest different behaviors for the left neighbor. P07-012 only flips the left neighbor if it is 0, while P07-013 always flips the left neighbor. The training data does not resolve this ambiguity, so the correct rule remains uncertain.

## Action "C"

- When action is 'C' and glyph is 'g1', Flip the clicked cell (C). If the original value of C was 0, toggle the down neighbor (D). (evidence: P07-004, P07-016)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P07-004 and P07-016: P07-004 states flipping occurs regardless of original state, while P07-016 adds neighbor toggling when the cell is 0. Observed transitions in P07-016 show neighbor changes when the cell is 0, but P07-004's transitions do not. The correct rule must reconcile these, but the training data does not fully resolve the conflict.

## Action "D"

- When glyph is 'g3' and the clicked cell's value before the action is 0, Flip the clicked cell (D) to 1. No other cells are changed. (evidence: P07-019)
- When glyph is 'g3' and the clicked cell's value before the action is 1, Flip the clicked cell (D) to 0. No other cells are changed. (evidence: P07-019)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for 'g3' glyphs in bucket P07-005 conflicts with bucket P07-019's claim that flipping occurs regardless of the clicked cell's state. However, bucket P07-019's transitions align with all observed examples, including the counterexample where D was 1 and flipped to 0. The rule from P07-019 is validated by the transitions, while P07-005's condition about the neighbor being set to 0 is not universally applicable.

## Action "E"

- When clicked_value == 1, clicked_update: 0, stencil: self (evidence: P07-017, P07-006)
- When clicked_value == 0, clicked_update: 1, stencil: left (evidence: P07-018, P07-020)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for E=0 and D=0: P07-018 indicates D becomes 1, but P07-020 shows D remains 0.
- Inconsistent neighbor_table entries for (1,1) and (0,0) across different buckets.

## Action "F"

- When button 'g2' is clicked, flip the clicked cell's state (0→1 or 1→0), with no changes to neighboring cells (evidence: P07-007, P07-021)

The effect is unknown when no single branch applies.

## Action "G"

- When the action is G (glyph g1) and the before state's G is 1, Flip G to 0 with no changes to other cells. This is a self-stencil effect where only the clicked cell changes. (evidence: P07-008)

The effect is unknown when no single branch applies.

## Action "H"

- When glyph is 'g2' and clicked cell is 0, flip clicked cell (H) to 1, set right neighbor (I) to 0 (evidence: P07-023)
- When glyph is 'g2' and clicked cell is 1, flip clicked cell (H) to 0, flip left neighbor (G), set right neighbor (I) to 0 (evidence: P07-009, P07-010, P07-024)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about left neighbor (G) updates in P07-009 and P07-024 are resolved by observed transitions showing G is flipped when H is 1.

## Action "I"

- When the clicked cell is 'I' (glyph 'g1'), the 9th bit (button 'I') is toggled (0→1 or 1→0), with no changes to neighboring cells (evidence: P07-025)

The effect is unknown when no single branch applies.

### Unresolved

- The first bucket (P07-011) incorrectly specifies the 8th bit (button 'H') and claims the cell is set to 1, which conflicts with the second bucket's correct rule of toggling the 9th bit (button 'I'). The second bucket's rule aligns with all observed examples, including counterexamples where the bit changes from 1→0.
