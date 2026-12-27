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

When applying rules:
1. Check the clicked cell's value before the click.
2. For g2 and g3, apply rules only if the clicked cell's value matches the specified condition.
3. Use the original board state for all calculations.

**Rule Application**
- Apply rules to all cells simultaneously using original board states.
- For each glyph, define: 
  1. Which cells change
  2. Conditions (clicked cell state, neighbors)
  3. Neighbor update rules (use neighbor_table_00_01_10_11)

**Neighbor Handling**
- When analyzing transitions, explicitly check the clicked cell's original value (0 or 1) and its neighbors' original values.
- For boundary cells, note which neighbors are clipped (e.g., top row has no up neighbor).

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

For each glyph:
- g1: Flips the clicked cell when it is 0 (no neighbor changes). No effect when clicked on 1 (edge boundary behavior).
- g2: When clicked on 1, affects non-direct neighbor F (down_right stencil). No effect when clicked on 0.
- g3: Only flips the clicked cell when it is 1. No effect when clicked on 0 (boundary or neighbor conditions). Always check board edges for clipped neighbors.

**Key Principles**
- For each glyph, infer rules based on observed transitions: check clicked cell's original state (0/1) and neighbor interactions.
- Neighbors are updated based on (clicked, neighbor) pairs (00, 01, 10, 11) using neighbor_table_00_01_10_11.
- Same glyph may have identical rules across positions, but rules depend on original cell states, not positions.


## Reference: Boundary Condition Handling

This reference explains how to handle edge cases for g1, g2, and g3. Specifically:
- g1: Only affects existing neighbors (no right neighbor for I, no left neighbor for A)
- g2: Neighbor effects depend on pre-click value (0 vs 1)
- g3: Neighbor changes vary based on pre-click value:
  - If clicked cell is 0: flip cell and left/right neighbors
  - If clicked cell is 1: flip cell and up/down neighbors

- [transition-rule-boundaries](references/transition-rule-boundaries.md)

- [transition-rule-evidence](references/transition-rule-evidence.md)

## File references/transition-rule-boundaries.md

---
name: transition-rule-boundaries
description: Detailed boundary condition handling for glyph rules
---

## Boundary Condition Rules

### g1:
- Only affects existing neighbors (no right neighbor for I, no left neighbor for A)
- When clicked cell is 0: flip cell and existing neighbors
- When clicked cell is 1: flip cell and existing neighbors

### g2:
- Neighbor effects depend on pre-click value:
  - If clicked cell is 0: flip cell only
  - If clicked cell is 1: flip cell and adjacent neighbors

### g3:
- Neighbor changes vary based on pre-click value:
  - If clicked cell is 0: flip cell and left/right neighbors
  - If clicked cell is 1: flip cell and up/down neighbors
- Always clip at board edges

## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Evidence-based rules for glyph transitions
---

## g1 Rules
- 0-state: flip clicked cell only
- 1-state: flip clicked cell only

## g2 Rules
- 0-state: flip clicked cell only
- 1-state: flip clicked cell and adjacent neighbors

## g3 Rules
- 0-state: flip clicked cell and left/right neighbors
- 1-state: flip clicked cell and up/down neighbors

