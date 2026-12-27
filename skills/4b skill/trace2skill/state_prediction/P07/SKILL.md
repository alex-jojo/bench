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



**State-dependent rules**: Rules apply based on the clicked cell's value before the click. For same-glyph cells, 0 and 1 may have different effects on neighbors.

**Neighbor checks**: Always verify neighbors' original values and clicked cell's state before applying transitions.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



**Key Requirement**: For all three glyphs (g1, g2, g3), infer transition rules even when unclicked. Use initial state and goal to deduce behavior when no clicks are recorded. For example, if goal requires certain cells to be 0 and they are g3, assume g3 cells do not flip on click (as observed in failure memory).



**Glyph-specific rules**
- **g1**: Flips clicked cell (0→1, 1→0). No neighbor changes. Neighbor_table: 00→1, 01→0, 10→1, 11→1.
- **g2**: Flips clicked cell (0→1, 1→0). No neighbor changes. Neighbor_table: 00→0, 01→0, 10→0, 11→0.
- **g3**: Flips clicked cell (0→1, 1→0). Neighbors change based on (clicked, neighbor) state: 00→1, 01→0, 10→1, 11→1. Apply boundary clipping rules.



**Boundary behavior**
Clip at edges. For cells on boundaries, ignore out-of-bounds neighbors. Apply rules to remaining neighbors only. Check clicked cell's state (0/1) before applying transitions.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### g1
- Flips clicked cell. Neighbors (D or H) flip if original value was 0.

### g2
- Only flips clicked cell. No neighbor changes.

### g3
- Flips clicked cell. Neighbors change based on (clicked, neighbor) state: 00→1, 01→0, 10→1, 11→1.

## Boundary rules
- Neighbors are clipped at edges. Only valid neighbors are affected.

