---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

## Glyph Transition Rules

- **g1**: Flips self and down neighbor when clicked as 0; self and left neighbor when clicked as 1.
- **g2**: Flips self only, regardless of state.
- **g3**: Flips self and right neighbor when clicked as 0; self only when clicked as 1.

Always check the clicked cell's state (before click) to apply correct rule.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

### Glyph-specific transition rules
- **g1**: When clicked as 0, flip self and down neighbor (if exists); when clicked as 1, flip self and left neighbor (if exists).
- **g2**: Always flip self only. No neighbor effects.
- **g3**: When clicked as 0, flip self and right neighbor (if exists); when clicked as 1, flip self only.

### State-checking protocol
1. Record clicked cell's value (0/1) before applying rules.
2. Use original board state for all updates.
3. Neighbor changes depend on clicked cell's state and glyph-specific patterns.
4. Boundary cells follow rules without wrap-around.

### Prediction Checklist
1. Identify clicked cell's glyph, value, and neighbors.
2. Apply rule using original board state.
3. Flip targets based on (clicked, neighbor) pairs per neighbor_table.
4. Leave unmentioned cells unchanged.

**Critical Check**: If a glyph is not clicked in recorded attempts, explicitly note uncertainty in its rule until validated by observations. All glyphs (g1/g2/g3) must be tested through clicks to avoid unvalidated assumptions.
