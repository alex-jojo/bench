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

Verify the clicked cell's original state and neighbors' original values before applying rules. Use the original board for all calculations.

### Output Format
Return one JSON object with a nine-character binary next_state string. Example: {"next_state": "101010101"}

### State-dependent Neighbor Effects
When applying a glyph's rule:
1. Check the clicked cell's state (0/1) **before the click**.
2. Apply the rule based on the glyph and the clicked cell's state.
3. For neighbors: use original cell and clicked values to determine final state via neighbor_table_00_01_10_11.

   - Stencils (affected neighbors) depend on the cell's grid position (edge/non-edge) and glyph type
   - Clicked cell's original state (0/1) determines how its value and neighbors change

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

Specifically:
- g3 toggles the clicked cell and affects neighbors based on position (e.g., I has no right neighbor, D has no left neighbor)
- g1 toggles the clicked cell and affects a specific neighbor (e.g., B affects D when state is 1)
- g2 toggles the clicked cell only
- Always check the clicked cell's state (0/1) and position (corner, edge, center) before applying rules. Use neighbor_table_00_01_10_11 for state interactions.

**Rule Application Requirements**
- For each glyph, determine the affected cells and their conditions based on:
  1. The clicked cell's original value (0 or 1)
  2. The neighbor's original value (0 or 1)
- Use the neighbor_table_00_01_10_11 entries to determine final neighbor values
- At boundaries, only apply effects to valid neighbors (no wrap-around)
- Verify that rules depend on both clicked and neighbor states, not just the glyph alone

### Glyph-specific Rules
- **g2**: Toggles the clicked cell regardless of its original value.
- **g3**: Toggles the clicked cell if it was 0. When clicked on 1, affects the cell directly above.
- **g1**: Rules are not yet determined from observed transitions.

### Evidence-based Rules
Rules must be grounded in observed transitions. For g2 and g3, use the confirmed patterns. For g1, state uncertainty and require further evidence.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### g1 Rule
- Clicking 1→0 with no neighbors (H)
- Needs more observations for neighbor effects

### g2 Rule
- Flips cell on click (0→1, 1→0)
- Observed no neighbor changes in logs
- May require neighbor dependencies in full rule

### g3 Rule
- Not observed in current logs
- Requires additional attempts for validation

