# Complete skill directory

## File SKILL.md

---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

> **Critical workflow**: Always compare pre-click and post-click board states. Use original board values for all updates. Neighbor rules depend on both the clicked cell's value (0/1) and the neighbor's value. Before applying any transition, verify the clicked cell's pre-click state (0 or 1).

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
- **g1**: Flip self when 0; flip self and cell below when 1
- **g2**: Flip self regardless of state; flip diagonals (down-left/down-right) when 1
- **g3**: Flip self when 0; flip self and right neighbor when 1 (ignore right neighbor if at boundary)

### Boundary Handling
Out-of-bound neighbors are ignored. Always validate neighbor existence before applying transitions.

### Inference Steps
1. Compare full board states before/after clicks
2. Track clicked cell's pre-click state (0/1) and its effect on:
   - Self (flip/retain)
   - Neighbors (specific cells/none)
3. Use neighbor_table_00_01_10_11 patterns to determine:
   - Which cells change
   - How clicked state interacts with neighbor states
4. Verify boundary behavior (e.g., edge cells affecting fewer neighbors)

### Transition Prediction
1. Read clicked cell's initial state
2. Apply inferred rule for its glyph
3. For each affected cell:
   a. Use original values from the board state
   b. Apply neighbor_table_00_01_10_11 based on (clicked, neighbor) pair
   c. Write final value to next_state


- Refer to [transition-rule-evidence](references/transition-rule-evidence.md) for glyph-specific rules.## Key Workflow Steps

1. Read the board's A-I order
2. For the clicked glyph, check its pre-click state
3. Apply rules using original board values
4. For each neighbor, use neighbor_table_00_01_10_11 with (clicked, neighbor) pairs
5. Clip boundary neighbors and keep every other cell unchanged
6. Verify transitions match all recorded attempts

Refer to [transition-rule-evidence.md](#transition-rule-evidence) for glyph-specific rules. Always validate inferred rules against multiple recorded attempts.

## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1:
- Toggles self if clicked cell is 0; no change if 1.
- Neighbors: No direct effect (self-stencil).
- neighbor_table_00_01_10_11: 00→0, 01→1, 10→1, 11→0.

### g2:
- Toggles self regardless of pre-click state.
- Neighbors: Down_right (lower and right cells).
- neighbor_table_00_01_10_11: 00→1, 01→0, 10→0, 11→1.

### g3:
- Toggles self when clicked cell is 0; toggles self and right neighbor when 1 (ignore right neighbor if at boundary).
- Neighbors: Right cell (if exists).
- neighbor_table_00_01_10_11: 00→1, 01→0, 10→0, 11→1.

