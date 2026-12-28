# One-Step State Transitions

## Action "A"

- When glyph == 'g2', flip the clicked cell's value (0→1 or 1→0) with no neighbor changes (evidence: P05-001, P05-014)

The effect is unknown when no single branch applies.

## Action "B"

- When glyph is 'g1', clicked cell is flipped (0→1, 1→0), and the down neighbor is updated based on the neighbor_table entry for (new_clicked_value, original_neighbor_value). The neighbor_table is: 00→1, 01→1, 10→0, 11→0. (evidence: P05-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in buckets P05-015 and P05-016 about the down neighbor's behavior. The neighbor_table in P05-003 is consistent with observed transitions, while P05-015's claim of unconditional flipping contradicts the table-based logic. The correct rule is derived from the neighbor_table and transitions, not the bucket's conflicting hypothesis.

## Action "C"

- When button C (glyph 'g2') is clicked, Toggle the clicked cell's value (0↔1). (evidence: P05-004, P05-017)

The effect is unknown when no single branch applies.

## Action "D"

- When glyph is 'g3' and clicked cell is 1, flip D, flip E, flip F (evidence: P05-019)
- When glyph is 'g3' and clicked cell is 0, flip D, flip E (evidence: P05-006, P05-018)

The effect is unknown when no single branch applies.

## Action "E"

- When glyph is 'g3', Flip cell E and its right neighbor F (cells 4 and 5) using original values. Both cells are toggled (0→1, 1→0) in the next state. (evidence: P05-007, P05-008, P05-020)

The effect is unknown when no single branch applies.

### Unresolved

- Bucket P05-021 conflicts with the majority rule by suggesting toggling the left neighbor instead of the right neighbor, but its example does not align with the described effect.

## Action "F"

- When glyph == 'g1', state (evidence: P05-009, P05-022, P05-023)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in bucket P05-010 suggest inconsistent neighbor updates based on clicked cell value.

## Action "G"

- When action is G and glyph is g2, Flip the value of cell G (original state 0→1 or 1→0), leave all other cells unchanged. (evidence: P05-011, P05-024)

The effect is unknown when no single branch applies.

## Action "H"

- When action is H and glyph is 'g1', Flip the clicked cell (0 becomes 1, 1 becomes 0). No changes occur to neighboring cells. The stencil for H has no neighbors, so no further updates are applied. (evidence: P05-012, P05-025)

The effect is unknown when no single branch applies.

## Action "I"

- When the action is taken on cell 'I' (glyph 'g3'), Flip the value of cell 'I' (0→1 or 1→0) regardless of its original state. No neighbors are affected. (evidence: P05-013, P05-026)

The effect is unknown when no single branch applies.
