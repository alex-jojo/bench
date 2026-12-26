# One-Step State Transitions

## Action "A"

- When clicked cell is 1, flip clicked cell (index 0) and neighbor B (index 1) (evidence: P11-001, P11-014)
- When clicked cell is 0 and neighbor B is 1, flip clicked cell (index 0) and neighbor B (index 1) (evidence: P11-014)
- When clicked cell is 0 and neighbor B is 0, flip clicked cell (index 0), leave neighbor B (index 1) unchanged (evidence: P11-015)

The effect is unknown when no single branch applies.

## Action "B"

- When clicked cell is 0, flip the clicked cell (position 1) to 1, leaving all other cells unchanged (evidence: P11-016)
- When clicked cell is 1, flip the clicked cell (position 1) to 0, and possibly flip the cell at position 4 (E) if its original value was 1, but this is not consistently observed in the data (evidence: P11-003, P11-004)

The effect is unknown when no single branch applies.

### Unresolved

- The effect of clicking B (glyph g1) when the clicked cell is 1 is inconsistent across examples. Some transitions show only the clicked cell (position 1) flipping, while others also flip position 4 (E). This suggests the rule may depend on additional factors not captured in the provided data.

## Action "C"

- When clicked cell value is 1, flip clicked cell to 0, leave others unchanged (evidence: P11-005)
- When clicked cell value is 0, flip clicked cell to 1, leave others unchanged (evidence: P11-017)

The effect is unknown when no single branch applies.

## Action "D"

- When glyph is g2, Flip the clicked cell (D) and leave all other cells unchanged. The change depends only on the clicked cell's original value, not on its state before the click. No neighbors are affected. (evidence: P11-006, P11-018)

The effect is unknown when no single branch applies.

## Action "E"

- When clicked cell is 1, flip self to 0 (evidence: P11-007)
- When clicked cell is 0, flip self to 1 (evidence: P11-019)

The effect is unknown when no single branch applies.

## Action "F"

- When clicked cell is 1, flip clicked cell (F) and its down neighbor (I) (evidence: P11-008)
- When clicked cell is 0, flip clicked cell (F) and its down neighbor (I) (evidence: P11-020)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions show that clicking F (g1) with value 1 sometimes flips I and sometimes not, and similarly for value 0. The rule assumes flipping I when clicked cell is 1 or 0 based on majority of transitions, but this may not hold universally.

## Action "G"

- When action is G and glyph is g1, Toggle the clicked cell (G) value (0↔1), no other cells change. The stencil is self. (evidence: P11-010, P11-022)

The effect is unknown when no single branch applies.

## Action "H"

- When clicked cell is 1, flip clicked cell (H) to 0. if neighbor I is 0, flip I to 1; if I is 1, leave unchanged. (evidence: P11-011, P11-012, P11-023)
- When clicked cell is 0, flip clicked cell (H) to 1. if neighbor I is 1, flip I to 0; if I is 0, leave unchanged. (evidence: P11-023, P11-024)

The effect is unknown when no single branch applies.

## Action "I"

- When action is I (glyph g3), Flip the clicked cell (index 8) regardless of its original value. No neighbors are affected. (evidence: P11-013, P11-025)

The effect is unknown when no single branch applies.
