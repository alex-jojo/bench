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

### Glyph Transition Rules
- **g1**: Clicked as 0 flips self and the cell below (e.g., B→E, F→I); clicked as 1 flips self and the cell above (e.g., E→B, I→F)
- **g2**: Always flips self (0→1, 1→0) regardless of state. No neighbor effects.
- **g3**: Rule not yet determined; requires further observation of neighbor interactions and boundary behavior.

### Critical Workflow
1. Check clicked cell's state (0/1) before applying rules
2. For g1, verify neighbor changes match clicked state and boundary constraints
3. Apply changes simultaneously using original board state. Clip at boundaries (e.g., no cell below G)

### Validation Checklist
- Confirm neighbor effects align with clicked cell's state (0/1)
- Ensure boundary cells only affect valid neighbors
- Use neighbor_table_00_01_10_11 format for state-dependent interactions
- For g3, note that neighbor effects are unconfirmed and may vary

### Applying the Rules
1. Read board state in A-I order
2. Identify clicked glyph and its value
3. Apply state-dependent rules (0/1) for affected cells
4. Use neighbor_table_00_01_10_11 to calculate final values
5. Clip boundary cells and preserve unchanged cells
