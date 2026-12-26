# One-Step State Transitions

## Action "A"

- When clicked cell is 1, Flip clicked cell to 0, no neighbor changes (evidence: P12-002)
- When clicked cell is 0, Flip clicked cell to 1, no neighbor changes (evidence: P12-016)

The effect is unknown when no single branch applies.

### Unresolved

- No counterexamples for tested conditions, but untested scenarios where clicked cell is 0 may have different outcomes if other rules apply

## Action "B"

- When clicked cell is 1, flip clicked cell (B) to 0. For neighbors, if right (C) is 0, flip to 1; if right (C) is 1, flip to 0. For down (E), if 0, flip to 1; if 1, flip to 0. However, observed transitions show inconsistency in neighbor updates (e.g., some transitions only flip C, others only E, others both, others none). Thus, the exact neighbor behavior is unresolved. (evidence: P12-004, P12-005, P12-006, P12-017, P12-018, P12-019, P12-022)
- When clicked cell is 0, flip clicked cell (B) to 1. Neighbor updates are unresolved due to inconsistent transitions showing different combinations of right (C) and down (E) flips or no flips. (evidence: P12-004, P12-005, P12-006, P12-017, P12-018, P12-019, P12-022)

The effect is unknown when no single branch applies.

### Unresolved

- The exact neighbor updates (right and down) for B when clicked are inconsistent across transitions, making it impossible to determine a definitive rule without additional data on neighbor_table_00_01_10_11 for glyph g1.

## Action "C"

- When clicked cell value is 1, flip clicked cell to 0, no other changes (evidence: P12-007)
- When clicked cell value is 0, flip clicked cell to 1, no other changes (evidence: P12-023)

The effect is unknown when no single branch applies.

### Unresolved

- No transitions show cases where the clicked cell is 0 or 1 but other cells change; however, the rules are mutually exclusive and fully cover the observed data.

## Action "D"

- When clicked cell is 1, flip the clicked cell (D) and the cell above it (A) (evidence: P12-001)
- When clicked cell is 0, flip the clicked cell (D) only (evidence: P12-024)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules exist for when the clicked cell is 0: some transitions show flipping only D (bucket P12-024), while others show flipping both D and A (bucket P12-015). The rule cannot be uniquely determined for this case.

## Action "E"

- When clicked cell is 1, flip the clicked cell (E) and its up (B) and left (D) neighbors if they are 1 (evidence: P12-003, P12-008)
- When clicked cell is 0, flip the clicked cell (E) and its up (B) and left (D) neighbors if they are 0 (evidence: P12-020, P12-021, P12-025)
- When unknown neighbor states, unresolved (evidence: P12-003, P12-008, P12-020, P12-021, P12-025)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for E=1 and E=0 cases based on neighbor values; some transitions suggest neighbor-dependent flips while others imply fixed stencil without explicit value checks. The exact neighbor_table for (clicked, neighbor) = 00, 01, 10, 11 remains ambiguous in the provided data.

## Action "F"

- When clicked cell is 1, flip clicked cell (F). if down neighbor (I) is 0, flip I (evidence: P12-010, P12-011)
- When clicked cell is 0, flip clicked cell (F). if down neighbor (I) is 1, flip I (evidence: P12-026, P12-027)

The effect is unknown when no single branch applies.

### Unresolved

- The rule assumes the down neighbor (I) is always the cell directly below F (row 2, column 3 → row 3, column 3). This matches the board layout but should be explicitly confirmed if the environment allows variable neighbor relationships.

## Action "G"

- When glyph is g3, flip the clicked cell's value (G) and leave all other cells unchanged (evidence: P12-012, P12-028)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked cell value is 1, self-only stencil: clicked cell flips from 1 to 0 (evidence: P12-013)
- When clicked cell value is 0, self-only stencil: clicked cell flips from 0 to 1 (evidence: P12-029)

The effect is unknown when no single branch applies.

## Action "I"

- When clicked cell is 0 or 1, flip the clicked cell's value (0↔1), leave all other cells unchanged (evidence: P12-014, P12-030)

The effect is unknown when no single branch applies.
