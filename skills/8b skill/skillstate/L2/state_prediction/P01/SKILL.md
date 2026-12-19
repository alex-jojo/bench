# One-Step State Transitions

## Action "A"

- When button is A, flip the value of A; all other cells remain unchanged (evidence: P01-013)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked_value == 1, clicked_update: flip; left_neighbor_update: flip (evidence: P01-001, P01-012)
- When clicked_value == 0, clicked_update: flip (evidence: P01-015)

The effect is unknown when no single branch applies.

### Unresolved

- Uncertainty about neighbor interactions for other glyphs or different neighbor configurations.
- Ambiguity in how lookup tables apply to compound stencils beyond left_neighbor.

## Action "C"

- When clicked_cell_value == 1, flip clicked_cell (C) and flip left neighbor (B) (evidence: P01-003, P01-014)
- When clicked_cell_value == 0, flip clicked_cell (C) (evidence: P01-016)

The effect is unknown when no single branch applies.

## Action "D"

- When button D is clicked, clicked_update: flip the value of D; all other cells remain unchanged (evidence: P01-004)

The effect is unknown when no single branch applies.

### Unresolved

- The skill in bucket P01-017 suggests conditional behavior based on the clicked cell's value, but the recorded transitions in P01-004 demonstrate toggling regardless of prior state. Since recorded results take precedence, the toggle rule is fully consistent with all observed transitions and counterexamples.

## Action "E"

- When E is 1, flip E and F (evidence: P01-005, P01-006)
- When E is 0, flip E (evidence: P01-018)

The effect is unknown when no single branch applies.

## Action "F"

- When button F is clicked, clicked_update: flip the value of the clicked cell (position 5 in state_order), all other cells remain unchanged (evidence: P01-007, P01-019)

The effect is unknown when no single branch applies.

## Action "G"

- When original G is 1, toggle G and toggle H (evidence: P01-008, P01-009)
- When original G is 0, toggle G only (evidence: P01-020)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for H toggling depends on G's original value, which introduces conditional behavior. The exact implementation requires checking G's state before the click.

## Action "H"

- When clicked_cell_value == 0, clicked_update = 1 (evidence: P01-010, P01-021)
- When clicked_cell_value == 1, clicked_update = 0 (evidence: P01-010, P01-021)

The effect is unknown when no single branch applies.

### Unresolved

- Potential interactions with other buttons not tested in this dataset

## Action "I"

- When action is I, flip I's value; all other cells retain their original values (evidence: P01-022)

The effect is unknown when no single branch applies.

### Unresolved

- The rule applies universally to I (g1) clicks without value conditions, but there are 3 counterexamples where the flip direction contradicted the initial assumption. The exact update is confirmed by 10 examples, but the contradictions indicate potential ambiguity in edge cases not observed in training data.
