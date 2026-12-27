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

For each glyph:
1. Check the clicked cell's value (0 or 1)
2. Apply the rule based on the glyph and clicked value
3. For neighbors: 
   - Use original values
   - Apply neighbor_table_00_01_10_11 based on (clicked, neighbor) pairs
4. Update all cells simultaneously using original board state

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



### Glyph Transition Rules

- **g1**: Flips the clicked cell regardless of its original state.
- **g2**: When the clicked cell is 0, flips the clicked cell and its right (B) and down (D) neighbors. If the cell is in the top row, only the cell and right neighbor are flipped. If in the leftmost column, only the cell and down neighbor are flipped.
- **g3**: When the clicked cell is 0, flips the clicked cell and its right neighbor (F/H). When the clicked cell is 1, flips the clicked cell and its left neighbor (A/E). If the cell is on the edge, only the cell and relevant neighbor are flipped.

### Boundary Conditions

- Top row cells have no up neighbor.
- Bottom row cells have no down neighbor.
- Leftmost column cells have no left neighbor.
- Rightmost column cells have no right neighbor.


## Reference: Transition Rule Evidence

## Reference: Transition Rule Evidence

[Link to references/transition-rule-evidence.md] for detailed examples of neighbor_table_00_01_10_11 entries and their application to different glyphs.