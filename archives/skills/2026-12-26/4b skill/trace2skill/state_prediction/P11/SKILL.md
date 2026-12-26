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



**Neighbor Rules**: For each glyph, the transition rule specifies how neighbors change based on the clicked cell's original value (0 or 1). Use the neighbor_table_00_01_10_11 to determine final neighbor states.

**References**
For detailed transition rule examples, see [transition-rule-evidence.md](references/transition-rule-evidence.md).

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



**Key verification steps:**
- Check the clicked cell's value (0/1) before the click
- Verify neighbor positions relative to the clicked cell
- Confirm boundary conditions (edge/corner cells have limited neighbors)
- Use repeated clicks on same glyph to identify consistent patterns

**State-dependent rule application**
Check whether the clicked cell is 0 or 1 before the click. For each glyph, infer how its effect varies based on the clicked cell's state (e.g., flipping the cell or its neighbors differently for 0 vs 1).

**Glyph-specific rules:**
- For each glyph, infer: 
  1. Which cells change
  2. Conditions (cell value, position) that trigger changes
  3. How rules apply at board edges (clipped neighbors)
- Test same glyph on different cells to validate consistency


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed analysis of observed transitions for g1/g2/g3
---

## Glyph g1
- No neighbors affected. Clicking a 0 flips it to 1; clicking a 1 flips it to 0.

## Glyph g2
- Affects left neighbor. Clicking a 1 flips itself and left neighbor. Clicking a 0 flips only itself.

## Glyph g3
- Affects right neighbor. Clicking a 1 flips itself and right neighbor. Clicking a 0 flips only itself.

## Value-dependent Behavior
The clicked cell's value determines flip patterns. For example, g2's effect depends on whether the clicked cell was 0 or 1 before the click.

