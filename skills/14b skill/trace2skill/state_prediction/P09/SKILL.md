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
Check whether the clicked cell is 0 or 1 before the click. Apply glyph rules conditionally based on this value (e.g., g1's behavior differs for 0 vs 1).
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


## Validation Checkpoints

Before applying a rule:
1. Confirm the clicked cell's original value (0 or 1) from the board state.
2. Apply the glyph's value-dependent stencil, **clipping at board boundaries** (ignore out-of-bounds neighbors).
3. Ensure neighbor updates use the **original board state** (pre-click values), not intermediate changes.
4. Confirm no **chained clicks** are triggered by this action.
5. For g1 and g2, test edge cases explicitly (e.g., column 3 for g1's right-neighbor rule, row 1 for g2's up-left rule).


## Glyph Transition Rules (Evidence-Based)

### g1
- **Clicked value = 0**: Flips the clicked cell and its right neighbor (if exists). Example: In H18 step 3, clicking D (g1, 0) flipped D and E.
- **Clicked value = 1**: Flips the clicked cell and its down-right neighbor (if exists). Example: In H16 step 3, clicking E (g1, 1) flipped E and I.
- **Uncertainty**: Conflicting evidence exists for g1's behavior when clicked on 0 (some records suggest flipping down neighbor instead of right). Verify against all observed transitions.

### g2
- **Clicked value = 0**: Flips the clicked cell and its left neighbor (if exists). Example: In H18 step 7, clicking F (g2, 0) flipped F and E.
- **Clicked value = 1**: Flips the clicked cell and its left neighbor (if exists). Example: In H12, clicking C (g2, 1) flipped only C (no left neighbor exists).
- **Uncertainty**: Some success records suggest additional up/up-left neighbor flips for g2 when clicked on 0. Further evidence needed to confirm.

### g3
- **Any clicked value (0 or 1)**: Flips only the clicked cell. No neighbor changes. Example: In H15 step 1, clicking G (g3, 0) flipped only G.

> When applying rules, always use the original board state before the click. Clip at board boundaries (e.g., no cell above for row 1 in g2's case). Verify these rules against all observed transitions before applying to new boards.
