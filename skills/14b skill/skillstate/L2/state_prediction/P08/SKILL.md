# One-Step State Transitions

## Action "A"

- When clicked cell is 1, flip clicked cell (A) and right neighbor (B) if B is 1 (evidence: P08-001, P08-014)
- When clicked cell is 0, flip clicked cell (A) only (evidence: P08-015)

The effect is unknown when no single branch applies.

### Unresolved

- Need to confirm if B's flip is conditional on its original value in all cases, as some transitions suggest this while others may imply unconditional flipping when A is 1.

## Action "B"

- When button B is clicked and has glyph g1, stencil: down; clicked_update: flip; neighbor_table_00_01_10_11: [1,1,1,1] (neighbor E is set to 1 regardless of original value) (evidence: P08-003, P08-004, P08-016, P08-017)

The effect is unknown when no single branch applies.

## Action "C"

- When clicked cell is 0 or 1, flip the clicked cell's value (0→1 or 1→0), leave all other cells unchanged (evidence: P08-005, P08-018)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell is g2, flip the clicked cell's value (0→1 or 1→0), leave all other cells unchanged (evidence: P08-006, P08-019)

The effect is unknown when no single branch applies.

## Action "E"

- When clicked cell is 1, flip E only (evidence: P08-008)
- When clicked cell is 0, flip E only (evidence: P08-021)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions show that clicking E (g1) when it is 1 may or may not flip H, and when it is 0 may or may not flip H. No consistent rule can be derived from the provided transitions.

## Action "F"

- When clicked cell is 1, flip clicked cell to 0 (evidence: P08-009)
- When clicked cell is 0, flip clicked cell to 1 (evidence: P08-022)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell value is 0, flip clicked cell to 1 (evidence: P08-023)
- When clicked cell value is 1, flip clicked cell to 0 (evidence: P08-010)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked cell is 1, flip clicked cell (H) and right neighbor (I) if I is 1 (evidence: P08-011, P08-012)
- When clicked cell is 0, flip clicked cell (H) and right neighbor (I) if I is 1 (evidence: P08-024)
- When clicked cell is 0 and I is 0, flip clicked cell (H) only (evidence: P08-025)

The effect is unknown when no single branch applies.

### Unresolved

- The exact mechanism for neighbor updates when the clicked cell is 0 and I is 0 is not fully defined in the training data, but no conflicting evidence was found.

## Action "I"

- When clicked cell is 1, flip clicked cell to 0 (evidence: P08-013)
- When clicked cell is 0, flip clicked cell to 1 (evidence: P08-026)
- When clicked cell is 0 or 1, stencil: self; neighbor_table: [[], [], [], []] (evidence: P08-013, P08-026)

The effect is unknown when no single branch applies.
