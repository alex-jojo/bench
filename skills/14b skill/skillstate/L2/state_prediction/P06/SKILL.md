# One-Step State Transitions

## Action "A"

- When clicked cell is 1, flip clicked cell (A) to 0 (evidence: P06-001)
- When clicked cell is 0, flip clicked cell (A) to 1 (evidence: P06-015)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 0, toggle clicked cell to 1, no neighbors changed (evidence: P06-004, P06-018)
- When clicked cell is 1, toggle clicked cell to 0, no neighbors changed (evidence: P06-004)

The effect is unknown when no single branch applies.

## Action "C"

- When clicked_cell is C and glyph is g2, state_diff (evidence: P06-002, P06-003, P06-016, P06-017)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell is 0 or 1, flip the clicked cell (D) to 1 - value[D] if 0, 0 if 1; no other cells change (evidence: P06-019)
- When clicked cell is 1, flip the clicked cell (D) to 0; no other cells change (evidence: P06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Whether the toggle applies to all g3 buttons universally, not just D in this instance; whether other glyphs have similar toggle behavior not shown here

## Action "E"

- When glyph is g1, Flip the clicked cell (E), its right neighbor (F), and its down neighbor (H). (evidence: P06-006, P06-009, P06-020, P06-023)

The effect is unknown when no single branch applies.

## Action "F"

- When clicked cell (F) is 1, flip clicked cell (F) to 0; no other changes (evidence: P06-011)
- When clicked cell (F) is 0, flip clicked cell (F) to 1; no other changes (evidence: P06-026)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 1, flip G and its right neighbor H (evidence: P06-012, P06-013, P06-027)
- When clicked cell is 0, set G to 1 and set H to 1 (evidence: P06-028)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for clicked cell value 0: some set H to 1, others flip H. The rule for G=0 is uncertain due to inconsistent neighbor updates.

## Action "H"

- When clicked cell is g2, flip clicked cell and up/left neighbors (evidence: P06-010, P06-021, P06-025)
- When clicked cell is g2 and value is 0, flip clicked cell and up/left neighbors (evidence: P06-007, P06-022)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting conditions: Some buckets specify 'clicked cell is 0' while others apply unconditionally. Transitions show consistent effect regardless of clicked cell's value (0 or 1) when glyph is g2. The rule should apply universally for g2 glyphs, but earlier buckets with value-dependent conditions may be outdated.

## Action "I"

- When glyph is g1, flip the clicked cell's value (evidence: P06-014, P06-029)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for glyph g1 appears to toggle the clicked cell's value regardless of its initial state, as supported by both buckets. However, the first bucket's transitions only show 1→0, while the second shows 0→1. The combined effect is a toggle, but the individual transitions suggest that the rule might be conditional on the initial value. This ambiguity remains unresolved due to incomplete transition coverage in the provided data.
