---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

Before applying transitions, explicitly check the clicked cell's original value (0 or 1) and its neighbors' original values. Stencil effects depend on the clicked cell's value and neighbor positions. For g2/g3, verify position-based effects (e.g., center vs. edge cells). At boundaries, clip effects to valid cells.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

For each glyph:
- **g1**: Flip the clicked cell if it's 1. No neighbor changes. No observations exist to determine its rule; additional clicks on g1 cells are required.
- **g2**: Flip the clicked cell if it's 1. Toggle neighbors based on their original values (0→1, 1→0) for specific patterns. Clicking a 0 toggles it to 1 with no neighbor changes.
- **g3**: Flip the clicked cell if it's 1. Flip the cell and its left neighbor if it exists (boundary clipping applies). Clicking a 0 toggles it to 1 with no neighbor changes.

Use neighbor_table_00_01_10_11 for (clicked, neighbor) pairs. For position-boundary checks: up/down/left/right neighbors only exist if within board limits. All changes apply simultaneously using original board states.


## Reference: Transition Rule Evidence

Derive rules by:
1. Recording clicked cell value (0/1)
2. Identifying valid neighbors (check boundaries)
3. Using neighbor_table_00_01_10_11 for (clicked, neighbor) pairs
4. Applying entries to determine neighbor updates
5. Verifying that rules match observed transitions