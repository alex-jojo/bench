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

### Glyph-Specific Rules
- **g1**: Clicking 0 flips self and right neighbor; clicking 1 flips self and left neighbor
- **g2**: Clicking 0 flips self and diagonals; clicking 1 flips self and vertical neighbors
- **g3**: Clicking 0 flips self and horizontal neighbors; clicking 1 flips self and left neighbor

### Verification Steps
1. Check clicked cell's state (0/1) before applying rules
2. Apply neighbor effects using neighbor_table_00_01_10_11 based on original states
3. Clip boundary interactions (ignore out-of-bounds neighbors)
4. Apply all changes simultaneously using original board state

### Boundary Handling
- Leftmost cells have no left neighbor
- Topmost cells have no top neighbor
- Rightmost cells have no right neighbor
- Bottommost cells have no bottom neighbor

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for confirmed glyph behaviors. Prioritize clicking g3 buttons (B, C, D) to gather transition rules, as their behavior remains unobserved and critical for solving goals like '111001010'.


## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- Clicking 0 flips self and right neighbor
- Clicking 1 flips self and left neighbor

### g2
- Clicking 0 flips self and diagonals
- Clicking 1 flips self and vertical neighbors

### g3
- Clicking 0 flips self and horizontal neighbors
- Clicking 1 flips self and left neighbor

*Evidence from H06: g3's self-flip was consistent across states; g2's behavior depended on clicked cell state; g1's neighbor interaction conditions were incomplete*

