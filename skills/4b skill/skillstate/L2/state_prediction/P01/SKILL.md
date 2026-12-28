# One-Step State Transitions

## Action "A"

- When clicked_cell_glyph == 'g1', Flip the clicked cell (A) and leave all neighbors (B, D) unchanged. (evidence: P01-002, P01-013)

The effect is unknown when no single branch applies.

## Action "B"

- When glyph is 'g3' and state is 0, clicked cell (B) and left neighbor (A) become 1 (evidence: P01-012)
- When glyph is 'g3' and state is 1, clicked cell (B) and left neighbor (A) become 0 (evidence: P01-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P01-001 and P01-015: When glyph is 'g3', state 1 triggers both cell and neighbor to 0 (P01-001) vs. cell flip only (P01-015). Observed transitions in P01-012 suggest a general rule for (clicked, neighbor) pairs, resolving this conflict by applying the neighbor_table for (clicked, neighbor) = 00, 01, 10, 11 as [1,1,1,0].

## Action "C"

- When clicked_cell_value == 0, clicked_update: 1, neighbors: none (evidence: P01-016)
- When clicked_cell_value == 1, clicked_update: 0, neighbors: B (left neighbor) (evidence: P01-014)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions in P01-003 suggest clicking 'C' may flip A and B when C is 0, conflicting with P01-016's rule of flipping only C when C is 0. This ambiguity arises from inconsistent observed outcomes in the training data.

## Action "D"

- When action is 'D' (glyph 'g3'), Flip the value of the clicked cell (D). The stencil is 'self', affecting only the clicked cell. (evidence: P01-004, P01-017)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for 'D' (glyph 'g3') must flip the value of the clicked cell regardless of its original state, as evidenced by both buckets. However, the transition data in bucket P01-004 only shows D toggling from 1→0, while bucket P01-017 shows D toggling from 0→1. This confirms the universal flip rule, as all observed transitions demonstrate the toggling behavior.

## Action "E"

- When clicked cell is 'E' (glyph 'g2'), Flip the clicked cell (E) and apply the neighbor_table to the right neighbor (F) based on the original values of E and F before the action. The left neighbor (D) is not affected. (evidence: P01-006, P01-018)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in P01-005 and P01-006: P01-005 claims flipping left/right neighbors when E is 1, but transitions show only the right neighbor is updated. P01-006's neighbor_table aligns with transitions, while P01-005's description is inconsistent with observed results.

## Action "F"

- When the clicked cell (F) is 0 or 1 before the click, the clicked cell (F) toggles its value (0 becomes 1, 1 becomes 0). No changes to other cells. (evidence: P01-019)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (P01-007 and P01-019) are resolved by prioritizing the general toggle rule (P01-019) over the specific flip rule (P01-007) as the latter is a subset of the former.

## Action "G"

- When clicked_cell_value == 1, set clicked_cell to 0, flip right neighbor (H) (evidence: P01-008, P01-009)
- When clicked_cell_value == 0, set clicked_cell to 1, no neighbor changes (evidence: P01-020)

The effect is unknown when no single branch applies.

## Action "H"

- When action is H, The clicked cell (H) is flipped (0→1 or 1→0). Neighbors are not updated, and unaffected values remain unchanged. (evidence: P01-010, P01-021)

The effect is unknown when no single branch applies.

## Action "I"

- When button I is clicked, Toggle the value of button I (0→1 or 1→0). No changes to neighboring cells. (evidence: P01-022)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about neighbor effects between buckets P01-011 and P01-022 are resolved by observing that all transitions in P01-022 show only the clicked cell changes, aligning with the environment's 'self' stencil rule for g1.
