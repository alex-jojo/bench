# One-Step State Transitions

## Action "A"

- When clicked cell is 0 or 1, flip clicked cell (A) from 0 to 1 or 1 to 0, no neighbors affected (evidence: P04-001, P04-013)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is g2, flip the clicked cell (B) and its right neighbor (C) regardless of their original values (evidence: P04-003, P04-014, P04-016)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting L1 hypotheses suggest conditional behavior based on clicked cell value (0/1), but observed transitions consistently show unconditional flipping of B and C for all g2 clicks. The rule is derived directly from transitions, not L1 claims.

## Action "C"

- When clicked cell is g3, flip clicked cell (C) and its left neighbor (B) regardless of clicked cell's value (evidence: P04-004, P04-015, P04-017)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell is 1, flip clicked cell to 0 (evidence: P04-007)
- When clicked cell is 0, flip clicked cell to 1 (evidence: P04-020)

The effect is unknown when no single branch applies.

## Action "E"

- When clicked cell is E (glyph g3), flip the clicked cell (E) and its left neighbor (D) (evidence: P04-005, P04-019)

The effect is unknown when no single branch applies.

## Action "F"

- When clicked cell F is 0 or 1, Flip the clicked cell (F) only. No neighbors are affected. (evidence: P04-008, P04-021)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 1, flip clicked cell to 0, no neighbors changed (evidence: P04-009)
- When clicked cell is 0, flip clicked cell to 1, no neighbors changed (evidence: P04-022)

The effect is unknown when no single branch applies.

### Unresolved

- No observed cases where clicking g1 affects neighbors; behavior for other scenarios (e.g., chained clicks) not specified

## Action "H"

- When clicked cell is 1, flip H and I to 0 (evidence: P04-010)
- When clicked cell is 0, flip H and I to 1 (evidence: P04-023)
- When glyph is g2, flip H and I regardless of their original values (evidence: P04-011, P04-024)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting conditions in buckets P04-010 and P04-023 suggest value-dependent effects, but P04-011 and P04-024 indicate glyph-based rules. The transitions show consistent flipping of H and I when glyph is g2, regardless of their original values.

## Action "I"

- When clicked cell is 1, flip the clicked cell (I) to 0 (evidence: P04-012)
- When clicked cell is 0, flip the clicked cell (I) to 1 (evidence: P04-025)

The effect is unknown when no single branch applies.

### Unresolved

- The rule could be simplified to 'flip the clicked cell (I) regardless of its value' if the transitions in P04-012 and P04-025 are consistent with both 0→1 and 1→0 behavior for glyph g1. However, the observed transitions in P04-012 only show 1→0 cases, while P04-025 includes 0→1 cases. This suggests the rule applies universally to glyph g1, but the limited examples in P04-012 may not fully confirm this.
