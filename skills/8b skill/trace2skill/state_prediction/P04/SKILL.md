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
- **g1**: Always toggles the clicked cell (0→1 or 1→0) regardless of pre-click value. No neighbor effects.
- **g2**: If clicked cell is 0, toggles self and right neighbor; if 1, toggles self and left neighbor. Boundaries ignore missing neighbors.
- **g3**: If clicked cell is 0, toggles self and right neighbor; if 1, toggles self and bottom-right neighbor. Diagonally opposite cells are unaffected.

### Verification Steps
1. Check clicked cell's state (0/1) before applying rules
2. Apply changes simultaneously using original board state
3. Clip boundary cells to prevent out-of-range access
4. Ensure no chained clicks or partial updates
5. For g3, distinguish between 0/1 triggers explicitly


## Transition Rule Analysis

1. Read the board state in A-I order.
2. For each click, record the clicked cell's initial value and its neighbors' values.
3. Apply the rule using the original board state, not updated values.
4. For g2: clicking 0 flips self and right neighbor; clicking 1 flips self and left neighbor.
5. For g1: flipping always occurs regardless of initial state.
6. For g3: clicking 0 flips self and right neighbor; clicking 1 flips self and bottom-right neighbor.
7. Boundary cells ignore missing neighbors (e.g., corner cells have fewer neighbors).

- [transition-rule-evidence](references/transition-rule-evidence.md)

## File references/transition-rule-evidence.md

## Glyph Rule Evidence
- **g1**: Flipping always occurs (e.g., D=0→1, C=1→0).
- **g2**: Clicking 0 flips self and right neighbor (e.g., F=0→1 and G=0→1); clicking 1 flips self and left neighbor (e.g., B=1→0 and A=0→1).
- **g3**: Clicking 0 flips self and right neighbor (e.g., A=0→1 and B=0→1); clicking 1 flips self and bottom-right neighbor (e.g., E=1→0 and I=0→1).

