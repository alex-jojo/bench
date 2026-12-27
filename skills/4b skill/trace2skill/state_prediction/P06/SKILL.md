---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.


### State Transition Rules
1. Clicked cell's state (0/1) determines neighbor updates.
2. Neighbor updates use original clicked value and original neighbor value.
3. Boundary cells: no neighbor changes for non-existent neighbors.
4. All changes apply simultaneously using original board state.

### Neighbor Update Logic
Neighbor updates are determined by the original board's (clicked, neighbor) state. Use neighbor_table_00_01_10_11 to determine final neighbor values.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

Based on observed transitions:
- **g1**: Flips the clicked cell (0→1 or 1→0) with no neighbor changes. No neighbor interactions observed.
- **g3**: Same as g1: no neighbor changes, only flipped cell.
- **g2**: Clicking a 0 flips the clicked cell and the cell directly above; clicking a 1 flips the clicked cell and the cell directly below. These effects depend on the original state before the click.

### Boundary Handling
At board edges, neighbors are clipped. For example:
- Clicking I (rightmost) affects no neighbors.
- Clicking G (bottom row) affects no neighbors.
- Clicking E affects F (right) and H (down).


## Reference

references/transition-rule-evidence.md: Detailed stencil examples for g1, g2, g3 with neighbor effects and boundary conditions.