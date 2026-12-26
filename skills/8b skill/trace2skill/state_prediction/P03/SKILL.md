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


**Critical Step**: Before applying any glyph rule, **check the clicked cell's value (0/1)**. For glyphs like g2, this determines whether neighbor interactions occur (e.g., g2 toggles itself and left neighbor only when clicked as 1). Always use the original board state for calculations. If evidence is insufficient for a glyph's 0-state behavior, explicitly state uncertainty.


### Glyph-specific rules
- **g1**: Value 1 flips itself, right (C), and down (E) neighbors; value 0 flips itself and left (A) neighbor.
- **g2**: Value 1 flips itself, left (B), and up (A) neighbors; value 0 flips itself and right (C) neighbor.
- **g3**: Value 0 flips itself, right (C), and down (E) neighbors; value 1 flips itself, left (B), and up (A) neighbors. Always use original board state for calculations. Verify neighbor existence before applying rules.



**Analysis Workflow**:
1. For each glyph, record pre-click state of clicked cell (0/1)
2. Track all cells that change post-click, noting their position relative to clicked cell
3. For each changed cell, determine if its update depends on clicked cell's value (0/1)
4. Document exact stencil (e.g., 'self', 'right', 'down_right') and conditions for each glyph
5. Verify rules with multiple observations before applying to new boards



**Critical Check**: When a non-adjacent cell flips after clicking a glyph, re-evaluate stencil assumptions. For example, clicking B (g1, 1) affecting E (down) indicates the rule may involve 'down' or 'down_right' stencils, not just immediate neighbors.


See [transition-rule-evidence.md](#transition-rule-evidence) for detailed examples of state-dependent behavior.


### Success Patterns
- **g1 Click on 0**: Flips itself to 1 without affecting neighbors.
- **g3 Click on 1**: Flips itself to 0 without affecting neighbors.
- **g2 Click on 0**: Flips itself to 1 without affecting neighbors.

Always check the clicked cell's value (0/1) before applying glyph rules. Neighboring effects depend on both the clicked cell and neighbor's original values.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

### Transition Rule Evidence
#### g1 state-1 example
Clicking B (g1) when it was 1 flipped B, C, and E. This confirms the stencil: self (B), right (C), down (E).
#### g2 examples
Clicking A (g2) in both 0 and 1 states only flipped itself, confirming state-agnostic self-flip.
#### g3 state-0 example
Clicking E (g3) when it was 0 flipped only itself, indicating self-only behavior in state-0.

