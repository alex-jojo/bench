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


### Glyph Transition Rules
- **g1**: Clicking toggles the clicked cell itself
- **g2**: Clicking toggles the clicked cell itself
- **g3**: 
  - If clicked cell is 1: flip self and left neighbor (if exists)
  - If clicked cell is 0: flip self only
  - Edge cells have fewer neighbors

Always apply changes simultaneously using original board state.

### Verification Steps
1. Check clicked cell's pre-click value (0/1)
2. Apply rules based on glyph and cell state
3. For g3, verify left neighbor existence before flipping
4. Compare full board transitions from recorded attempts

[reference: transition-rule-evidence.md]

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


**Critical Check:** If a glyph is not clicked in any attempt, its transition rule cannot be determined. Explicitly note uncertainty for such glyphs and prioritize testing all three glyphs (g1, g2, g3) across multiple attempts to ensure complete rule recovery.

### Glyph Transition Rules
- **g1**: Toggles itself only (no neighbor effects) regardless of value (confirmed by B and H transitions in H08).
- **g2**: Toggles itself only (confirmed by E and F transitions). Neighbor interactions are uniform across all glyphs.
- **g3**: 
  - If clicked cell is 1: flip self and left neighbor (if exists)
  - If clicked cell is 0: flip self only
  - Edge cells (A, C, G, I) have no left neighbor

### Core Rule
Clicking any glyph toggles the clicked cell's state (0→1 or 1→0) based on its pre-click value. Neighbor interactions are conditional and glyph-specific.

### Validation Steps
1. Record clicked cell's pre-click value
2. Compare full board state before/after click
3. Track neighbor interactions based on original values
4. Apply boundary conditions (edges/corners) to distinguish rules

[reference: transition-rule-evidence.md]

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Glyph Rule Evidence

### g1 Rule
- Clicking B (g1, 0) → flipped to 1
- Clicking H (g1, 1) → flipped to 0
- Consistent self-flip regardless of state

### g2 Rule
- Clicking G (g2, 1) → flipped to 0
- Clicking E (g2, 1) → flipped to 0
- Always flips self

### g3 Rule
- Clicking C (g3, 1) → flips C and B
- Clicking C (g3, 0) → flips C only
- Clicking A (g3, 0) → no change (no left neighbor)
- Edge cells follow reduced neighbor rules

