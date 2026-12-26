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


### Glyph-Specific Transition Rules
- **g1**: When clicked as 0, flips cell and toggles adjacent cells (up, down, left, right); when clicked as 1, flips cell and toggles diagonal neighbors (up-left, up-right, down-left, down-right). Boundary cells have clipped neighbors.
- **g2**: Always flips its cell (0→1, 1→0) regardless of state. No neighbor effects.
- **g3**: When clicked as 0, flips cell and toggles adjacent cells (up, down, left, right); when clicked as 1, flips cell and toggles horizontal neighbors (left, right). Boundary cells follow clipping rules.

### Critical Workflow
1. Record clicked cell's pre-click value (0/1)
2. Apply glyph-specific flip rules using original board state
3. For neighbors: use neighbor_table_00_01_10_11 with original clicked and neighbor values
4. Clip boundary effects (e.g., edge cells have reduced neighbors)
5. Preserve unchanged cells and avoid chaining clicks

### Validation Checklist
- Confirm clicked cell's pre-click value
- Note glyph-specific neighbor stencils (e.g., down_right)
- Apply state-dependent rules (e.g., g1's 0→adjacent vs 1→diagonal behavior)
- Verify boundary clipping (e.g., H's right neighbor only)
- Use iterative clicks to progressively align with goal

### Strategic Guidance
- Prioritize edge/corner cells (A, H, I) first to minimize unintended neighbor interactions
- Use sequential adjustments for precise control, especially with state-dependent glyphs (g1/g3)
- Always verify clicked cell's state (0/1) before applying rules
- Clicking any glyph toggles its value (0→1 or 1→0) regardless of neighbors

### Uncertainty Note
Rules for edge cases (e.g., g3 on column 1 when clicked as 0) remain undetermined. Use neighbor-aware clicking and sequential flipping (as in success records) to handle ambiguous scenarios.
