# One-Step State Transitions

## Action "A"

- When clicked cell is 1, flip A and flip B if B is 1 (evidence: P07-001)
- When clicked cell is 0, flip A only (evidence: P07-014)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 1, flip clicked cell to 0; for left neighbor, if original value is 0, flip to 1; else, leave unchanged. (evidence: P07-003, P07-012)
- When clicked cell is 0, flip clicked cell to 1; set left neighbor to 1 regardless of original value. (evidence: P07-013, P07-015)

The effect is unknown when no single branch applies.

### Unresolved

- Need to confirm if left neighbor (A) is always set to 1 when B is 0, and if the condition for A's flip when B is 1 is strictly based on A's original value.

## Action "C"

- When clicked cell is 1, toggle cell C (0↔1), no change to neighbors (evidence: P07-004)
- When clicked cell is 0, toggle cell C (0↔1), no change to neighbors (evidence: P07-016)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting bucket conditions: P07-004 assumes C=1 is possible (but has no transitions where C=0→1), while P07-016 assumes C=0 is possible (but has no transitions where C=1→0). Combined transitions show toggling in both directions, but no bucket contains both cases.

## Action "D"

- When clicked cell value is 1, toggle clicked cell to 0, no neighbor changes (evidence: P07-005)
- When clicked cell value is 0, toggle clicked cell to 1, no neighbor changes (evidence: P07-019)

The effect is unknown when no single branch applies.

### Unresolved

- Whether neighbor cells are ever affected by clicking D (glyph g3) is not confirmed by the provided transitions. All observed effects show no neighbor changes regardless of clicked cell value.

## Action "E"

- When clicked cell is 1, flip clicked cell to 0, set left neighbor to 1 if it was 0, else leave it as 1 (evidence: P07-006, P07-017)
- When clicked cell is 0, flip clicked cell to 1, set left neighbor to 1 if it was 0, else leave it as 1 (evidence: P07-018, P07-020)
- When all cases, flip clicked cell, set left neighbor to 1 if it was 0 (evidence: P07-006, P07-017, P07-018, P07-020)

The effect is unknown when no single branch applies.

## Action "F"

- When the action is on a button with glyph g2 and the clicked cell is 1, flip the clicked cell (index 5) from 1 to 0 and leave all other cells unchanged (evidence: P07-007)
- When the action is on a button with glyph g2 and the clicked cell is 0, flip the clicked cell (index 5) from 0 to 1 and leave all other cells unchanged (evidence: P07-021)

The effect is unknown when no single branch applies.

## Action "G"

- When clicked cell is 1, Flip the clicked cell (position 6) from 1 to 0; all other cells remain unchanged. (evidence: P07-008)
- When clicked cell is 0, Flip the clicked cell (position 6) from 0 to 1; all other cells remain unchanged. (evidence: P07-022)

The effect is unknown when no single branch applies.

### Unresolved

- The provided transitions only cover cases where the clicked cell is 0 or 1, but do not confirm whether clicking G (glyph g1) when the cell is 1 might affect neighbors in ways not observed in the given examples.

## Action "H"

- When clicked cell H is 1, flip H and flip I if I is 1 (evidence: P07-009)
- When clicked cell H is 0, flip H and flip I if I is 1 (evidence: P07-010, P07-023, P07-024)
- When clicked cell H is 0 and I is 0, flip H only (evidence: P07-024)
- When clicked cell H is 0 and I is 1, flip H and I (evidence: P07-023)

The effect is unknown when no single branch applies.

### Unresolved

- The rule depends on the clicked cell's value and the right neighbor's original value, but the exact conditions for I's flip are not consistently defined across all transitions. Some transitions show I flipping only when it was 1, while others suggest I flips regardless of its value when H is 0. This ambiguity requires further clarification.

## Action "I"

- When clicked cell is 0 or 1, Flip the clicked cell's value (0↔1) and leave all other cells unchanged. (evidence: P07-011, P07-025)

The effect is unknown when no single branch applies.
