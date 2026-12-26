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
- **g1**: Flip the clicked cell regardless of its value. Adjacent cells (up, right, down, left) flip if clicked cell is 0; no neighbor changes if clicked cell is 1.
- **g2**: Clicking 1 flips cell and right neighbor (if exists); clicking 0 flips cell only. No neighbor changes for g2(0).
- **g3**: Clicking 1 flips cell and left neighbor (if exists); clicking 0 flips cell and right neighbor (if exists). Edge cells only flip present neighbors.

### Critical Checks:
1. Always verify clicked cell value (0/1) before applying rules
2. For boundary cells, adjust neighbor stencils (e.g., H has no right neighbor)
3. Use neighbor_table_00_01_10_11 to resolve ambiguous transitions
4. Preserve original board state for simultaneous updates

### Boundary Handling:
- Edge cells have reduced neighbor sets
- Clicking edge cells may affect fewer or different neighbors than internal cells

See [Transition Rules](references/transition-rule-evidence.md) for detailed glyph behavior. Always record pre-click board state, track cell changes, and use failed attempts to eliminate incorrect rule candidates. For uncertain rules, explicitly state limitations based on incomplete evidence.


## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- **Behavior**: Flip clicked cell regardless of value. Adjacent cells flip if clicked cell is 0; no neighbor changes if clicked cell is 1.

### g2
- **Behavior**: Clicking 1 flips cell and right neighbor (if exists); clicking 0 flips cell only. No neighbor changes for g2(0).

### g3
- **Behavior**: Clicking 1 flips cell and left neighbor (if exists); clicking 0 flips cell and right neighbor (if exists). Edge cells only flip present neighbors.

**Validation Examples**:
- H05 error: g2's right neighbor flip was misinterpreted as left neighbor
- Success memory: D (g3,1) → E (right neighbor) flip confirmed directionality

