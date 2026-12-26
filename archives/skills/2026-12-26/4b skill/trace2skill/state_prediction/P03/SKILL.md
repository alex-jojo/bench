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

### Glyph-specific rules

- **g1**: Flips clicked cell when 0. When 1, flips clicked and right neighbor (B→E, H→I). No effect on other neighbors.
- **g2**: Flips clicked cell and up/left neighbors when 1. No effect otherwise.
- **g3**: Flips clicked cell when 1. No effect otherwise.

### Neighbor_table entries
- **g1**: 00→0, 01→1, 10→1, 11→0
- **g2**: 00→1, 01→0, 10→0, 11→1
- **g3**: 00→0, 01→1, 10→0, 11→1

### Verification steps
1. Confirm clicked cell's original state (0/1)
2. Apply rules only to cells explicitly observed in transitions
3. Clip neighbors at boundaries, no chained effects

### Boundary and Positional Notes
- g1's right neighbor only affects cells B→E and H→I
- g2/g3 only affect clicked cell regardless of position
- Neighbors are clipped at edges (e.g., no cell below row 3)
- Always use original board states for neighbor calculations



**Key Constraints**
- Neighbor_table depends on clicked cell's value (0/1)
- Boundary conditions: clip at edges, ignore out-of-bound neighbors
- Same glyph rules apply but with value-dependent effects



**Reference: Transition Rule Evidence**
For g1: 0-click only affects cell itself (step 5). For g2: 1-click affects left neighbor (step 2). For g3: boundary clicks only affect cell (step 3). Use neighbor_table_00_01_10_11 to resolve conflicts.
