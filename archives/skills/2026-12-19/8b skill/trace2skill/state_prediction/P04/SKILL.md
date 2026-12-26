---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.


## Execution Strategy
1. Verify clicked cell's state (0/1) before applying rules
2. For g3, check left/down neighbors (if exist) when clicked as 0
3. For g3, check right/up neighbors (if exist) when clicked as 1
4. Use neighbor_table_00_01_10_11 format to capture state-dependent interactions
5. Apply all changes simultaneously using original board state

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


### Glyph-Specific Rules
- **g1**: Toggles itself regardless of pre-click state (0→1 or 1→0). No neighbor effects.
- **g2**: 
  - Clicked as 0: Toggles itself.
  - Clicked as 1: Toggles itself and the right neighbor (wrapping to A if in column 3).
- **g3**: 
  - Clicked as 0: Toggles left and down neighbors (if exist).
  - Clicked as 1: Toggles right and up neighbors (if exist).

### Critical Workflow
1. Record full board state before clicking
2. Identify clicked cell's glyph, pre-click value, and position
3. Apply state-dependent neighbor rules using original values
4. Simultaneously update all affected cells
5. Verify boundary handling by checking neighbor existence


### Verification Steps
1. Confirm neighbor updates depend on clicked cell's original value (0 vs 1)
2. Validate wrap-around behavior for edge cells (e.g., column 3's right neighbor wraps to column 1)
3. Ensure all changes use pre-click states for consistency

### Application Workflow
1. Prioritize clicking g3 cells first to capture state-dependent neighbor patterns
2. For g2/g1, focus on self-flip behavior and edge case handling
3. Always apply changes simultaneously using original board state
4. Clip boundary accesses and preserve unchanged cells
