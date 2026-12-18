# Complete skill directory

## File SKILL.md

---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

> **Reference:** [transition-rule-evidence.md](references/transition-rule-evidence.md) contains detailed glyph rules with boundary conditions and neighbor interaction patterns.## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.



> **Reference:** [transition-rule-evidence.md](#transition-rule-evidence) contains detailed glyph rules with boundary conditions and neighbor interaction patterns.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

### Glyph-specific rules
- **g1**: Clicking 0 flips itself and the cell below; clicking 1 flips itself and the cell to the right.
- **g2**: Always flips its cell regardless of pre-click value (confirmed by H16 step 2/3). No neighbor changes observed.
- **g3**: Clicking 0 flips itself and the cell to the right; clicking 1 flips itself and the cell below.

### Analysis Workflow
1. Record full pre-click board state
2. Identify clicked cell's glyph and value
3. Apply value-dependent rules (0/1) for self-flip and neighbor effects
4. Use neighbor_table_00_01_10_11 to calculate exact neighbor updates
5. Clip boundary interactions as per rules

### Validation Checklist
- Confirm boundary behavior (e.g., edge cells affect fewer neighbors)
- Verify rules apply consistently across all board layouts
- Test inferred rules with multiple examples (edges vs. center)
- Ensure neighbor effects differ based on clicked cell's value

### Clicking Strategy
1. Prioritize central cells for maximum neighbor impact
2. Systematically address discrepancies by targeting specific regions
3. Conserve clicks by using remaining attempts for refinement


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### g1 Rule
- Clicking g1 (0): Flips itself and the cell below.
- Clicking g1 (1): Flips itself and the cell to the right.

### g2 Rule
- Always flips its cell regardless of pre-click value. No neighbor changes observed (confirmed by H16 step 2/3).

### g3 Rule
- Clicking g3 (0): Flips itself and the cell to the right if it exists.
- Clicking g3 (1): Flips itself and the cell below if it exists.

**Boundary Handling:** Non-existent neighbors are ignored. Corner cells apply rules to existing neighbors only.

