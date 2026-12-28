# One-Step State Transitions

## Action "A"

- When clicked cell is 'A' (glyph 'g3'), Flip the clicked cell (A) from 0 to 1 or 1 to 0. No changes to neighboring cells. (evidence: P04-013)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between bucket P04-001 (flips only when cell is 1) and P04-013 (always toggles). Observed transitions in P04-013 confirm universal toggling, so P04-001's claim is invalid.

## Action "B"

- When glyph is 'g2', Flip the clicked cell (B) and its right neighbor (C). (evidence: P04-002, P04-003, P04-016)

The effect is unknown when no single branch applies.

## Action "C"

- When action is 'C' (glyph 'g3'), clicked cell (C) and its left neighbor (B) are toggled (0→1 or 1→0) using original values (evidence: P04-004, P04-015, P04-017)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked_cell.glyph == 'g1', toggle clicked_cell (D) and if clicked_cell.value == 0 and neighbor.value == 0, toggle neighbor (E) (evidence: P04-007, P04-020)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P04-007 and P04-020: P04-007 states that 'g1' toggles the cell regardless of neighbors, while P04-020 specifies neighbor toggling only when cell and neighbor are 0. Observed transitions in P04-020 confirm neighbor toggling under specific conditions, but P04-007's general toggle rule also applies. The correct rule must reconcile both: toggle the cell, and toggle the neighbor only when cell and neighbor are 0.

## Action "E"

- When glyph is 'g3', clicked cell (E) and its left neighbor (D) are flipped (0→1 or 1→0) based on their original values. (evidence: P04-006, P04-018, P04-019)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in P04-005 and P04-006 suggest ambiguity when the clicked cell's value is 1, but observed transitions in P04-006 and P04-018 consistently support flipping regardless of the clicked cell's value.

## Action "F"

- When glyph is 'g2', Flip the clicked cell's value (0 ↔ 1). No neighbors are affected. (evidence: P04-008, P04-021)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked_cell is 'G' and glyph is 'g1', Flip the clicked cell's value (0→1 or 1→0). No changes to neighbors. (evidence: P04-009, P04-022)

The effect is unknown when no single branch applies.

## Action "H"

- When H is 1, Flip H and its right neighbor (I). (evidence: P04-011, P04-023)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P04-010 and P04-011 when H is 1. The recorded results (transitions) indicate that when H is 1, I is set to 0 in P04-010, but flipped in P04-011. This discrepancy suggests uncertainty in the exact behavior when H is 1 and I is 0.

## Action "I"

- When clicked_cell_glyph == 'g1', clicked_update = 1 - original_value; neighbor_update = original_value (evidence: P04-012)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for bucket P04-025 conflicts with the general toggle rule for 'g1' glyphs. The neighbor flip condition in P04-025 is inconsistent with the observed transitions, as it incorrectly applies to non-11 states (e.g., 00 → 1).
