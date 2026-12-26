# One-Step State Transitions

## Action "A"

- When clicked cell is 0 or 1, toggle clicked cell (0 becomes 1, 1 becomes 0), no neighbors affected (evidence: P10-001, P10-014)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 0, flip clicked cell to 1, no neighbor changes (evidence: P10-016)
- When clicked cell is 1, flip clicked cell to 0, no neighbor changes (evidence: P10-003)

The effect is unknown when no single branch applies.

### Unresolved

- P10-016 transitions only show clicked cell 0 cases; no data confirms behavior when clicked cell is 1

## Action "C"

- When clicked cell (C) is 1 and left neighbor (B) is 1, flip C and B (evidence: P10-002)
- When clicked cell (C) is 1 and left neighbor (B) is 0, flip C only (evidence: P10-004)
- When clicked cell (C) is 0 and left neighbor (B) is 0, flip C and B (evidence: P10-015)
- When clicked cell (C) is 0 and left neighbor (B) is 1, flip C only (evidence: P10-017)
- When unresolved, insufficient data to determine effect (evidence: P10-002, P10-004, P10-015, P10-017)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell is 0, flip D to 1, no neighbors changed (evidence: P10-018)
- When clicked cell is 1, flip D to 0, no neighbors changed (evidence: P10-005)

The effect is unknown when no single branch applies.

## Action "E"

- When clicked cell is 0, flip clicked cell only (evidence: P10-019)
- When clicked cell is 1, flip clicked cell and possibly flip right neighbor (F), but conflicting transitions prevent definitive rule (evidence: P10-006, P10-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for g2 button E when clicked cell is 1: some transitions show right neighbor (F) is flipped, others show no change to F. Rule cannot be uniquely determined without additional constraints.

## Action "F"

- When clicked cell is 1, flip clicked cell to 0, leave others unchanged (evidence: P10-008)
- When clicked cell is 0, flip clicked cell to 1, leave others unchanged (evidence: P10-020)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 1, flip clicked cell (G) to 0; leave H unchanged (evidence: P10-010)
- When clicked cell is 0 and right neighbor (H) is 1, flip clicked cell (G) to 1 and flip right neighbor (H) to 0 (evidence: P10-021, P10-022)
- When clicked cell is 0 and right neighbor (H) is 0, flip clicked cell (G) to 1; leave H unchanged (evidence: P10-022)
- When clicked cell is 1 and right neighbor (H) is 0, flip clicked cell (G) to 0 and flip right neighbor (H) to 1 (evidence: P10-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence exists for H's behavior when G is 1 (P10-009 vs P10-010) and when G is 0 and H is 0 (P10-021 vs P10-022). The rule depends on both clicked cell's value and right neighbor's original value, but some combinations are not consistently observed.

## Action "H"

- When clicked cell is H (glyph g1), Flip the clicked cell (index 7) between 0 and 1. All other cells remain unchanged. (evidence: P10-012, P10-024)

The effect is unknown when no single branch applies.

## Action "I"

- When clicked cell is 1, flip the clicked cell (I) and its left neighbor (H) if H is 1; otherwise, flip only I (evidence: P10-011, P10-013)
- When clicked cell is 0, flip the clicked cell (I) and its left neighbor (H) if H is 0; otherwise, flip only I (evidence: P10-023, P10-025)
- When uncertain, the effect depends on the original value of the left neighbor (H), which is not explicitly defined in the rules (evidence: P10-011, P10-013, P10-023, P10-025)

The effect is unknown when no single branch applies.

### Unresolved

- The effect of clicking I (g3) depends on the original value of the left neighbor (H), which introduces ambiguity in the rule. Different transitions show that when the clicked cell is 1 and H is 1, both are flipped, but when H is 0, only I is flipped. Similarly for when the clicked cell is 0. This dependency on the neighbor's value complicates the rule and introduces uncertainty in cases where the neighbor's value is not explicitly checked.
