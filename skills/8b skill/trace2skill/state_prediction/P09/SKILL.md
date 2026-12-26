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
- **g1**: Clicking a 0 flips it to 1 and flips neighbors F and H to 0. Clicking a 1 flips it to 0 without affecting neighbors.
- **g2**: Clicking a 0 flips it to 1 and flips the left neighbor; clicking a 1 flips it to 0 without affecting neighbors.
- **g3**: Rules not yet determined from available evidence

## Application Workflow
1. Check clicked cell's value (0/1) before applying rule
2. Apply changes simultaneously using original board state
3. Verify boundary handling (e.g., no cell above A)
4. For g1/g2/g3, use glyph-specific rules based on clicked value

## Verification Steps
1. Always check clicked cell's pre-click value (0/1) and position (edge/center)
2. Confirm neighbor interactions match rule's state-dependent conditions
3. When in doubt, compare against observed transitions in failure_memory
4. Clip at board boundaries and preserve unchanged cells during calculations

⚠️ *Critical Check*: Never assume neighbor interactions without observing state-dependent behavior. Use full board comparisons to infer rules.
