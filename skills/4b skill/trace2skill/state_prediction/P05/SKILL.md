---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.



**Neighbor Stencils**
- self: no neighbors
- adjacent: up, down, left, right
- compound: down_right (lower and right neighbors separately)
- edge: only applicable for boundary cells

**Neighbor Table Usage**
Use neighbor_table_00_01_10_11 for g2: 00→10, 01→11, 10→00, 11→01. For g3: 01→11, others remain unchanged.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



### Glyph-specific rules
- **g1**: Flip clicked cell. If clicked cell is in the middle (B, D, F), flip its down neighbor (e.g., B→0 and E→1). Edge cells (A, C, G, I) only flip self.
- **g2**: Flip clicked cell. If clicked cell is in the middle (B, D, F), flip its adjacent neighbors (up/down/left/right) based on neighbor_table_00_01_10_11. Edge cells only flip self.
- **g3**: Flip clicked cell. If clicked cell is in the middle (B, D, F), flip its right neighbor (e.g., D→0 and E→0). Edge cells (A, C, G, I) only flip self.

Apply these rules strictly, checking the clicked cell's state before the click and using original board values for neighbors.


## Reference

## transition-rule-evidence.md

### g1 Rule
- Clicked cell (0): flip self only
- Clicked cell (1): flip self only
- No neighbor effects unless in middle

### g2 Rule
- Clicked cell (0): flip self and adjacent neighbors (if within bounds)
- Clicked cell (1): flip self and adjacent neighbors (if within bounds)
- No neighbor effects at edges

### g3 Rule
- Clicked cell (0): flip self and right neighbor
- Clicked cell (1): flip self and right neighbor
- No left neighbor effects

**Boundary Exceptions**
- Edge cells: only flip self
- Corner cells: same as edge