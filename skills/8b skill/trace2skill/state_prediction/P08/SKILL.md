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

For each glyph, determine:
1. Whether the clicked cell toggles itself (observed in success records)
2. For neighbors: How their state (0/1) and the clicked cell's pre-click state (0/1) influence their post-click value
3. Whether boundary cells exhibit different neighbor behavior than internal cells

### Glyph Transition Rules (Inferred from Observations)
- **g1**: When clicked as 0, flips cell below; when clicked as 1, flips cell to the right.
- **g2**: When clicked as 0, flips cell to the right and below; when clicked as 1, flips cell above and left.
- **g3**: When clicked as 0, flips cell below and right; when clicked as 1, flips cell above and left.

## Critical Workflow
1. **Check glyph state** (0/1) before clicking
2. **Analyze neighbor positions** (up/down/left/right/corner)
3. **Prioritize high-impact clicks** affecting multiple cells
4. **Verify all transitions** using original board state
5. **Track state changes** for each glyph type (g1/g2/g3)

## Validation Checks
- Confirm neighbor updates use original clicked value
- Ensure boundary cells only affect valid neighbors
- Verify 0/1 state differences produce distinct outcomes
- Use neighbor_table_00_01_10_11 for precise updates
- Always check self state first
- Avoid repeated clicks unless testing boundary effects
