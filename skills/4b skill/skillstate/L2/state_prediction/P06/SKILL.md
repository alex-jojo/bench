# One-Step State Transitions

## Action "A"

- When button 'A' has glyph 'g2', Flip the value of button 'A' (0→1 or 1→0). (evidence: P06-001, P06-015)

The effect is unknown when no single branch applies.

## Action "B"

- When glyph is 'g3', Flip the clicked cell's value (0→1 or 1→0) without affecting neighbors. (evidence: P06-018)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between P06-004 and P06-018 resolved by observed transitions in P06-018, which demonstrate that 'g3' glyphs are universally flipped regardless of initial state.

## Action "C"

- When glyph is 'g2', Flip the clicked cell (C) and its left neighbor (B) regardless of their original values. This applies universally to 'g2' glyphs, as evidenced by transitions showing flips occur even when the clicked cell is 1 (e.g., before '110110001' becomes '101110001'). (evidence: P06-002, P06-003, P06-016)

The effect is unknown when no single branch applies.

### Unresolved

- The fourth bucket (P06-017) claims the rule applies only when the clicked cell is 0, but this contradicts cross-feedback counterexamples where the rule was applied to a cell with value 1. The observed results (e.g., '110110001' → '101110001') confirm the rule applies universally, so the P06-017 bucket's condition is invalid.

## Action "D"

- When the cell is 0, set to 1 (evidence: P06-019)
- When the cell is 1, set to 0 (evidence: P06-019)

The effect is unknown when no single branch applies.

### Unresolved

- Conflict between P06-005 and P06-019: P06-005 claims 'D' flips 1→0 only, while P06-019 claims 'D' toggles regardless of initial state. However, P06-019's transitions cover both 0→1 and 1→0 cases, and the environment's rules state that same-glyph actions depend on cell state. P06-019's rule is more comprehensive and aligns with observed transitions for all cases.

## Action "E"

- When action is E and glyph is 'g1' and value is 1, Flip the clicked cell (E) to 0. Flip its right neighbor (F) and down neighbor (H) regardless of their original values. Other cells remain unchanged. (evidence: P06-008, P06-023)

The effect is unknown when no single branch applies.

## Action "F"

- When action == 'F' and glyph == 'g3', Flip the clicked cell (F) regardless of its original state. (evidence: P06-011, P06-026)

The effect is unknown when no single branch applies.

## Action "G"

- When glyph is 'g1' and clicked cell value is 1, clicked cell becomes 0, right neighbor is flipped based on neighbor_table entry for (1, neighbor) (evidence: P06-012, P06-028)

The effect is unknown when no single branch applies.

## Action "H"

- When action is H and glyph is 'g2', clicked_update: flip H to 1 if 0, 0 if 1. Neighbors E (up) and G (left) are flipped: if original value is 0 → 1, 1 → 0. Other cells unchanged. (evidence: P06-010)

The effect is unknown when no single branch applies.

## Action "I"

- When glyph is 'g1' and clicked cell is 0, clicked_update: 1, neighbors: unchanged (evidence: P06-029)
- When glyph is 'g1' and clicked cell is 1, clicked_update: 0, neighbors: unchanged (evidence: P06-029)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in buckets P06-014 and P06-029 are resolved by prioritizing transitions from P06-029, which covers both 0→1 and 1→0 flips for 'g1' glyph. The 'self' stencil (no neighbors) is consistent with all transitions.
