---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



**Glyph Transition Rules**
- **g1**: Flips only the clicked cell. No neighbors are affected.
- **g2**: Flips the clicked cell and inverts neighbors based on their original state (neighbor_table: 00→0, 01→0, 10→1, 11→1). No boundary effects beyond existing cells.
- **g3**: Flips the clicked cell and the cell directly below it, if it exists. For g3, check the clicked cell's state (0/1) before applying rules.



**Neighbor Stencil Rules**
- Use 'self' for no neighbors, 'down_right' for lower-right neighbor.
- Apply stencil-specific neighbor updates based on original values. For g3, clicking I (1→0) flips cell and affects neighbor H (0→1). For g2, clicking E (0) has no effect.


## Reference

### transition-rule-evidence.md

#### g3 rules:
- Clicking I (1→0) flips cell and affects neighbor H (0→1)
- Neighbor updates depend on (clicked, neighbor) pair (original values)

#### g2 rules:
- Clicking E (0) has no effect
- Clicking F (0) has no effect
- Rule applies only when clicked cell is 1