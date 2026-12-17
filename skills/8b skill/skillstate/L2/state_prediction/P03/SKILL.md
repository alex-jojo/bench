# One-Step State Transitions

## Action "A"

- When button A is clicked, flip the value of A, leave all other cells unchanged (evidence: P03-001, P03-015)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty remains about the behavior of A=1 in P03-015 due to 1 counterexample and 5 uncertain cases not fully covered by observed transitions.

## Action "B"

- When clicked_cell_value == 1, toggle clicked_cell (B), toggle right neighbor (C), toggle down neighbor (E) (evidence: P03-002, P03-003, P03-005, P03-006)
- When clicked_cell_value == 0, toggle clicked_cell (B), leave all other cells unchanged (evidence: P03-017)

The effect is unknown when no single branch applies.

## Action "C"

- When clicked_cell_value == 1, clicked_update = flip; left_neighbor = flip (evidence: P03-004)
- When clicked_cell_value == 0, clicked_update = flip; left_neighbor = unchanged (evidence: P03-020)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for g2 glyphs depends on the clicked cell's initial value. When the cell is 1, the left neighbor is flipped; when 0, it is not. This distinction is consistently supported by multiple buckets. However, the exact behavior for other neighbors (e.g., right, down) is not specified in the training data, leaving potential ambiguity for untested scenarios.

## Action "D"

- When button D is clicked, flip the value of D (evidence: P03-009, P03-021)

The effect is unknown when no single branch applies.

## Action "E"

- When button E is clicked, flip the value of E (evidence: P03-010, P03-022)

The effect is unknown when no single branch applies.

## Action "F"

- When button F, glyph g2, value 1, clicked cell flips, left (E) and up (C) neighbors flip (evidence: P03-007, P03-008, P03-019)

The effect is unknown when no single branch applies.

### Unresolved

- When the clicked cell is F (glyph g2) with value 0, the rule is ambiguous. The bucket P03-023 suggests flipping only the clicked cell, but other buckets do not provide consistent examples for this case.

## Action "G"

- When button G is clicked, clicked_update: flip the value of G; all other cells remain unchanged (evidence: P03-011, P03-024)

The effect is unknown when no single branch applies.

## Action "H"

- When state['H'] == '1', flip H and I (evidence: P03-012)
- When state['H'] == '0', flip I (evidence: P03-012)
- When state['H'] != '0' and state['H'] != '1', no change (evidence: P03-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions in bucket P03-025 suggest flipping H regardless of its state, which contradicts the conditional behavior in P03-012. The exact dependency on H's state versus glyph-specific rules for 'g1' remains unresolved.

## Action "I"

- When action is 'I', flip the clicked cell (position 8) and leave all other cells unchanged (evidence: P03-014, P03-026)

The effect is unknown when no single branch applies.
