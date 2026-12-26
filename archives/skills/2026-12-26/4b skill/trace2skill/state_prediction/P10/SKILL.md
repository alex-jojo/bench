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
- up: row-1, same column
- down: row+1, same column
- left: same row, column-1
- right: same row, column+1
- down_left: row+1, column-1
- down_right: row+1, column+1
- up_left: row-1, column-1
- up_right: row-1, column+1

**Transition Steps**
1. Check clicked cell's original value (0 or 1)
2. Apply glyph-specific flip rule
3. Use original board state for all calculations
4. Apply changes simultaneously to affected cells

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
- **g1**: Flips clicked cell when 0, flips clicked cell and down neighbor when 1 (position-dependent)
- **g2**: Always flips clicked cell; right neighbor flips only when clicked on G (position-specific)
- **g3**: Flips clicked cell and left neighbor when 0, flips clicked cell only when 1 (state-dependent)

**Key Requirements**
- Check clicked cell's original value (0 or 1)
- Neighbors are clipped at boundaries; only existing neighbors are affected
- Use neighbor_table_00_01_10_11 for neighbor value calculations


## Reference: g1 transition rules

g1 rules: Clicking 0 in D flips D and E; clicking 0 in B only flips B. Clicking 1 in A flips A, but clicking 0 in C flips C. Rule depends on cell position and original state.

## Reference: g2 transition rules

g2 rules: Only affects right neighbor when clicked on G. Clicking G (0) flips G and sets H to 0. Other g2 cells do not affect neighbors. Rule is position-specific.

## Reference: g3 transition rules

g3 rules: Edge cells (A, C) flip based on original state. Clicking A (1) flips to 0; clicking C (0) flips to 1. Middle cells follow a different pattern. Rule depends on cell position and original state.