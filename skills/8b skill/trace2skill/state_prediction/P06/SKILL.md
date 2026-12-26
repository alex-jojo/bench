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
- **g1**: Clicked 0 → flip self, right (F), and down (H) neighbors; clicked 1 → flip self, left (B), and up (no neighbor). If at edge, omit absent neighbors.
- **g2**: Clicked 0 → flip self and left (B) neighbor; clicked 1 → flip self and right (F) neighbor. No diagonal effects.
- **g3**: Always flips self regardless of state. Neighbor interactions are uncertain due to conflicting evidence.

### Application Steps
1. Check clicked cell's value (0/1) before applying rules.
2. Apply glyph-specific rules using original board values.
3. Clip boundary interactions to valid adjacent cells.
4. Update all affected cells simultaneously using pre-click values.

### Notes
- g1/g2 behavior depends on clicked state (0/1) and neighbor stencils.
- g3's rule is consistently self-flip across evidence, but neighbor effects remain unverified.
