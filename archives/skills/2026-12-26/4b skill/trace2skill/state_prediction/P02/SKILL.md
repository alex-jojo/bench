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

Neighbor cells are updated based on the clicked cell's original state and glyph. For each glyph, determine how neighbors change using the (clicked, neighbor) pairs 00, 01, 10, 11 from neighbor_table_00_01_10_11.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

For g1: clicking 0 flips only the clicked cell; clicking 1 flips only the clicked cell. For g2: clicking 0 flips only the clicked cell; clicking 1 flips only the clicked cell. For g3: clicking 1 flips the clicked cell and its right neighbor (if exists). Always check cell boundaries before modifying neighbors.

When applying rules, verify neighbor existence. For g3, only flip right neighbor if it exists. For g1/g2, no neighbor changes regardless of clicked value.

### Glyph Transition Rules

- **g1**: Flips only the clicked cell (0→1 or 1→0) regardless of neighbor state.
- **g2**: Flips only the clicked cell (0→1 or 1→0) regardless of neighbor state.
- **g3**: Flips the clicked cell and its right neighbor (if exists) only when clicked cell is 1.

Use neighbor_table_00_01_10_11 for precise neighbor updates based on (clicked, neighbor) pairs.


## Reference: Transition Rule Evidence

## Reference: Transition Rule Evidence
[Read this when needing precise rules for g1/g2/g3]

This reference provides detailed transition rules for each glyph based on observed patterns. It includes:
- Cell change patterns for each glyph
- Conditions (clicked cell state) that trigger changes
- Neighbor interaction rules
- Boundary handling specifics

> See: [references/transition-rule-evidence.md](references/transition-rule-evidence.md)

## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed rules for g1, g2, g3 based on observed patterns

## Observed Patterns

### g1
- Clicking a 0 cell: Flips itself (0→1), affects neighbors as per neighbor_table_00_01_10_11
- Clicking a 1 cell: Flips itself (1→0), affects neighbors as per neighbor_table_00_01_10_11
- Neighbors: Down and right cells are affected based on clicked value

### g2
- Clicking a 0 cell: Flips itself (0→1), affects neighbors as per neighbor_table_00_01_10_11
- Clicking a 1 cell: Flips itself (1→0), affects neighbors as per neighbor_table_00_01_10_11
- Neighbors: Up and left cells are affected based on clicked value

### g3
- Clicking a 0 cell: Flips itself (0→1), affects neighbors as per neighbor_table_00_01_10_11
- Clicking a 1 cell: Flips itself (1→0), affects neighbors as per neighbor_table_00_01_10_11
- Neighbors: All adjacent cells (up/down/left/right) are affected based on clicked value

