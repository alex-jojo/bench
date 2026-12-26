---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.



### Key Rules
- Clicking any glyph cell flips its state (0→1 or 1→0) regardless of initial value
- Neighbors' changes depend on the original state of the clicked cell and their original values
- All instances of the same glyph follow identical transition rules

**State Transition Steps**
1. Check the clicked cell's initial value (0 or 1)
2. Apply flip to the clicked cell (0→1, 1→0)
3. For g2/g3: Apply neighbor effects based on clicked cell's value and glyph type
4. Clip at boundaries: only affect valid neighbors (e.g., G's right neighbor is H, not F)
5. Apply all changes simultaneously using the original board state

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



**Key Check**: For each glyph, check the clicked cell's original value (0/1) and its neighbors' original values. Neighbor effects depend on both the clicked cell's state and the neighbor's original state.

**Glyph Rules**: 
- g1: Flips the clicked cell only. No neighbor changes.
- g2: Flips the clicked cell only when it is 0 before the click. If clicked cell is 1, no neighbor changes.
- g3: Flips the clicked cell only when it is 0 before the click. If clicked cell is 1, no neighbor changes.

**Neighbor Stencils**: Use stencil names (e.g., down_right) to identify affected neighbors. For each neighbor, apply the rule based on (clicked, neighbor) = 00, 01, 10, 11.
