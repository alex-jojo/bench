---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

For each glyph, use neighbor_table_00_01_10_11 (clicked, neighbor) to determine neighbor changes. Neighbors are clipped at board boundaries. For example, clicking H (row 3, column 3) only affects up (G) and left (G) neighbors. Up-right (F) is invalid and not affected.

### Neighbor Stencils
- self: no neighbors
- up: row-1, same column
- down: row+1, same column
- left: same row, column-1
- right: same row, column+1
- up_left: row-1, column-1
- up_right: row-1, column+1
- down_left: row+1, column-1
- down_right: row+1, column+1

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

Ensure rules are consistent across all cells of the same glyph, regardless of position. For each glyph:
- g1: Clicking 0 flips the cell and its right/down neighbors; clicking 1 flips the cell and its left/up neighbors.
- g2: Clicking 0 flips the cell and its left/down neighbors; clicking 1 flips the cell and its right/up neighbors.
- g3: Clicking 0 flips the cell and its left/up neighbors; clicking 1 flips the cell and its right/down neighbors.

Always check the clicked cell's original value before applying rules. Neighbors are clipped at board boundaries. For g1 and g2, observed inconsistencies show rules vary based on neighbor direction, not just values.


## Reference: Transition Rule Evidence

references/transition-rule-evidence.md