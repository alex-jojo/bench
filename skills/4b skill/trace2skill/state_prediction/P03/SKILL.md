---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.



### Rule Application Checklist
- [ ] Confirm clicked cell's pre-click value
- [ ] Apply glyph-specific rule
- [ ] Check neighbor positions and boundaries
- [ ] Verify neighbor modifications using the rule's stencil

### Position and Value Awareness

- For glyph rules, analyze the cell's position (row/column) and its initial value (0/1) before applying transitions
- Position-dependent effects: g2 in row 1 affects left neighbor, while g2 in row 2 affects up neighbor
- Value-dependent effects: g3 on 1 flips down neighbor, while g3 on 0 flips up neighbor

### Boundary Constraints

- Only affect existing neighbors (no wrap-around)
- Corner cells (A, C, G, I) have fewer neighbors
- Edge cells (B, D, F, H) have 3 neighbors

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


- **g1**: Flips the clicked cell regardless of value. Affects neighbors B and D when the cell is 0 (neighbor_table_00_01_10_11: (0,0)→1, (0,1)→0). No neighbor changes when the cell is 1.
- **g2**: Flips the clicked cell only if it was originally 1. Affects left and down_right neighbors when the cell is 1 (e.g., clicking F affects E and I). No neighbor changes when the cell is 0.
- **g3**: Flips the clicked cell if it was originally 0. No neighbor changes regardless of cell state.
- Always check the clicked cell's original value before applying rules. Neighbor effects depend on both the glyph and the cell's original value.



**Critical Rule Dependency**: For each glyph, the transition rule depends on the original value (0 or 1) of the clicked cell. Clicking a 0 may affect neighbors differently than clicking a 1, even for the same glyph.

**Boundary Handling**: When analyzing neighbor effects, clip at board edges and only apply stencil rules to cells within bounds. Neighbors outside the board are unaffected.

**Neighbor Table Usage**: For each (clicked, neighbor) pair, use the neighbor_table_00_01_10_11 lookup to determine final neighbor values.
