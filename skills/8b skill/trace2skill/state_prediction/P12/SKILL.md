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


## Boundary Handling

Edge cells (A, C, G, I) have fewer neighbors. For example:
- Corner cells (A, C, G, I) have 2-3 neighbors
- Edge-middle cells (B, D, F, H) have 3 neighbors
Always clip at boundaries and explicitly state which neighbors are affected for each glyph.


## Glyph Transition Rules

- **g1**: Flips clicked cell. If clicked cell is 0, flip down neighbor; if 1, flip cell only (boundary cells ignore non-existent neighbors).
- **g2**: Always flips clicked cell. Neighbors remain unchanged (requires further verification for state-dependent interactions).
- **g3**: Flips clicked cell. If clicked cell is 1, flip all neighbors; if 0, flip cell only (boundary cells ignore non-existent neighbors).

Apply all changes simultaneously using the original board state. Check clicked cell's state (0/1) before applying rules.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


### Glyph-Specific Transition Rules
- **g1**: Clicked as 0 flips cell and down neighbor; clicked as 1 flips cell only.
- **g2**: Insufficient evidence to determine full rule. Clicked as 0 flips cell only; clicked as 1 may flip cell and upper neighbor (requires further verification).
- **g3**: Clicked as 0 flips cell only; clicked as 1 flips cell and all neighbors.

### Critical Validation Steps
1. Always check clicked cell's pre-click value (0/1) before applying rules.
2. Use original board state for neighbor value lookups; clip boundaries.
3. For neighbor interactions, specify exact stencil (e.g., upper, down) and value conditions.
4. Record full board state before and after each click for comparison.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- 0: Flip cell (0→1) and down neighbor (0→1 or 1→0)
- 1: Flip cell (1→0) only

### g2
- 0: Flip cell (0→1) only
- 1: Flip cell (1→0) and upper neighbor (0→1 or 1→0) [requires further verification]

### g3
- 0: Flip cell (0→1) only
- 1: Flip cell (1→0) and all neighbors (0→1 or 1→0)

Always use original board values. Neighbor interactions depend on clicked cell's initial state.

