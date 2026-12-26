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
- **g1**: Clicked 0 → flip self and down neighbor; clicked 1 → flip self and up neighbor.
- **g2**: Always flips self (regardless of value). No neighbor effects.
- **g3**: Clicked 0 → flip self and right neighbor; clicked 1 → flip self and left neighbor.

### Critical Workflow
1. Check clicked cell's value (0/1) from original board.
2. Apply glyph-specific stencil using original board state.
3. Clip at boundaries; do not chain updates.
4. Use neighbor_table_00_01_10_11 for neighbor updates based on (clicked, neighbor) pairs.


**Boundary Handling**: Clip at board boundaries; edge cells only affect valid neighbors. Always use original board state for simultaneous updates.

For detailed rule derivation, see [transition-rule-evidence](references/transition-rule-evidence.md).


## Transition Rule Checklist

1. Verify clicked cell's pre-click value (0/1)
2. Apply glyph-specific rules:
   - g2: Flip only self
   - g3: Right neighbor if 0, left neighbor if 1
   - g1: Below neighbor if 0, above neighbor if 1
3. Respect boundary clipping (no neighbors outside board)
4. Use original board state for all calculations

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### g1 Rule
- Clicking F (g1, 0) flips F and I; clicking F (g1, 1) flips F and E.

### g2 Rule
- Clicking C (g2, 0) flips C; clicking G (g2, 1) flips G.

### g3 Rule
- Clicking E (g3, 0) flips E and H; clicking E (g3, 1) flips E and B.

### Failure Examples
- g2 (A/C) only flips self; g3 (D/I) toggles self irrespective of neighbors.

