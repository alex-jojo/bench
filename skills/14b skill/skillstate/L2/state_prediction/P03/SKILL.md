# One-Step State Transitions

## Action "A"

- When clicked cell is 0 or 1, Flip the clicked cell (A) between 0 and 1. Neighbors remain unchanged. (evidence: P03-001, P03-015)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 1, flip B, C, E (evidence: P03-002, P03-003, P03-005, P03-006)
- When clicked cell is 0, flip B (evidence: P03-017)

The effect is unknown when no single branch applies.

## Action "C"

- When clicked cell is 1, flip clicked cell (C) and left neighbor (B) (evidence: P03-004, P03-016)
- When clicked cell is 0, flip clicked cell (C) only (evidence: P03-020)

The effect is unknown when no single branch applies.

## Action "D"

- When clicked cell is D (glyph g3), toggle the value of D (path /colors/3) regardless of its initial state (evidence: P03-009, P03-021)
- When clicked cell is D (glyph g3) and initial value is 0, set D to 1 (path /colors/3) (evidence: P03-021)
- When clicked cell is D (glyph g3) and initial value is 1, set D to 0 (path /colors/3) (evidence: P03-009)

The effect is unknown when no single branch applies.

## Action "E"

- When clicked cell is E (glyph g3), Flip the value of E (index 4) only. No neighbors are affected. (evidence: P03-010, P03-022)

The effect is unknown when no single branch applies.

## Action "F"

- When F == 1, flip F, up (C), and left (E) neighbors (evidence: P03-007, P03-008, P03-018, P03-019)
- When F == 0, flip F only (evidence: P03-023)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 1, flip clicked cell (index 6) to 0, no other changes (evidence: P03-011)
- When clicked cell is 0, flip clicked cell (index 6) to 1, no other changes (evidence: P03-024)

The effect is unknown when no single branch applies.

### Unresolved

- No evidence of neighbor effects for glyph g3; all transitions only modify the clicked cell.

## Action "H"

- When clicked cell is 1, flip clicked cell (H) and right neighbor (I) (evidence: P03-012, P03-013)
- When clicked cell is 0, flip clicked cell (H) only (evidence: P03-025, P03-013)

The effect is unknown when no single branch applies.

## Action "I"

- When clicked cell is g1, flip the clicked cell's value (0 to 1 or 1 to 0) and leave all neighbors unchanged (evidence: P03-014)
- When clicked cell is g1 and pre-click value is 0, set clicked cell to 1 and leave all neighbors unchanged (evidence: P03-026)

The effect is unknown when no single branch applies.

### Unresolved

- P03-014 and P03-026 describe conflicting conditions for g1 clicks: R1's first branch allows flips for both 0 and 1, while the second branch only applies when pre-click value is 0. The observed transitions in P03-014 include cases where g1 clicked on 1 flips to 0, which contradicts P03-026's claim that the rule only applies when the cell is 0. The correct rule should be the first branch, as it aligns with all observed transitions including counterexamples.
