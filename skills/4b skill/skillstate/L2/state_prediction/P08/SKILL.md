# One-Step State Transitions

## Action "A"

- When original_value['A'] == '1', flip A, if B is 1 flip B, if B is 0 set D to 0 (evidence: P08-001, P08-002, P08-014)
- When original_value['A'] == '0', flip A, if B is 1 flip B, else do nothing to B or D (evidence: P08-015, P08-014)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P08-002 and P08-001 regarding D's value when A is 1 and B is 0.

## Action "B"

- When glyph 'g1' and value before click is 0, clicked_update: 1, stencil: down, neighbor_table_00_01_10_11: 00→0, 01→1, 10→1, 11→1 (evidence: P08-016, P08-017)
- When glyph 'g1' and value before click is 1, clicked_update: 0, stencil: down, neighbor_table_00_01_10_11: 00→0, 01→1, 10→1, 11→1 (evidence: P08-016, P08-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in P08-003 and P08-016 about neighbor E's state: P08-003 claims E is flipped (0→1), while P08-016 explicitly sets E to 1 regardless of original value. The observed transitions in P08-016 confirm E is always 1 after B is clicked, overriding the first bucket's claim.

## Action "C"

- When button C has glyph g2, Toggle the clicked cell's value (0→1 or 1→0) and leave all neighboring cells unchanged. The toggle applies independently of the cell's original state. (evidence: P08-005, P08-018)

The effect is unknown when no single branch applies.

## Action "D"

- When the clicked cell's value is 0, toggle the clicked cell to 1 (evidence: P08-019)
- When the clicked cell's value is 1, toggle the clicked cell to 0 (evidence: P08-019)

The effect is unknown when no single branch applies.

### Unresolved

- The two buckets describe conflicting rules for the same action, but the observed transitions in bucket P08-019 consistently show toggling regardless of the cell's value. Bucket P08-006's rule is a subset of the broader pattern in P08-019, which is validated by all transitions. The conflicting claim in P08-006 is resolved by prioritizing the general rule in P08-019.

## Action "E"

- When clicked_cell_value is 0, clicked_cell flips to 1; neighbor H flips to 1 (evidence: P08-020)
- When clicked_cell_value is 1, clicked_cell flips to 0; neighbor H flips to 1 if H was 0, otherwise unchanged (evidence: P08-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P08-007 and P08-008: when clicked_cell_value is 1 and neighbor H was 0, P08-007 states H flips to 1, while P08-008 states H remains 0. This discrepancy is resolved by prioritizing P08-007's observed transition (110110100 → 110100110) over P08-008's (100110010 → 100100010).

## Action "F"

- When glyph is 'g3', Flip the clicked cell (F) regardless of its current value. Neighboring cells (E, G, and I) remain unchanged. (evidence: P08-009, P08-022)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 1, clicked cell (G) is flipped to 0; right neighbor (H) is flipped to 0 if it was 1 (evidence: P08-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P08-010 and P08-023: P08-023 claims G always flips regardless of state, but P08-010 specifies conditional flipping with neighbor effects. The observed transitions in P08-010 show H is sometimes flipped, while P08-023's transitions show H remains unchanged. The correct rule must reconcile these, but the environment reference states that same-glyph transitions depend on the clicked cell's value, supporting P08-010's conditional logic.

## Action "H"

- When glyph is 'g3', Flip the clicked cell (H) and set its right neighbor (I) to 0. (evidence: P08-012, P08-024, P08-025)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in bucket P08-025 suggest that only H is flipped, but transitions show I is set to 0. This ambiguity is resolved by the observed transitions, which consistently set I to 0 when H is clicked.

## Action "I"

- When glyph is 'g1', clicked_update: flip the clicked cell's value (0→1 or 1→0). No changes to neighbors. (evidence: P08-013)

The effect is unknown when no single branch applies.
