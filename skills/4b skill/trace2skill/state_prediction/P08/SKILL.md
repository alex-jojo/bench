---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.



### Transition Rule Verification
For each glyph, check:
1. Clicked cell value before transition
2. Neighbors' original values
3. Resulting neighbor values after transition
4. Match against observed transitions in error records

Transition rules depend on: 1) the glyph type, 2) the clicked cell's state (0/1) before the click, and 3) neighbor stencil interactions (as defined in the problem's rules).

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

Distinguish between glyphs g1/g2/g3: their rules depend on the clicked cell's state (0/1) before the click. Analyze neighbor effects using stencil rules even when no changes are observed in the provided steps. For each glyph:
- g1: Flips itself when clicked. Affects neighbors only if the clicked cell was 0 before the click.
- g2: Flips itself and affects left neighbor only if the clicked cell was 0 before the click. If the cell was 1, only flips itself.
- g3: (To be inferred from observed transitions)

**Neighbor dependency rules**: For each glyph, the effect on neighbors depends on their position relative to the clicked cell. Use the neighbor_table_00_01_10_11 to determine final values based on (clicked, neighbor) states.



**Rule application steps**: 1. Check clicked cell's state (0/1) and glyph 2. For each neighbor, determine their position relative to the clicked cell 3. Use neighbor_table_00_01_10_11 with (clicked, neighbor) states 4. Apply changes simultaneously using original board values

### Glyph Rules

- **g1**: When clicked on 0, flip the cell only (no neighbors). When clicked on 1, flip the cell and affect no neighbors.
- **g3**: When clicked on 1, flip the cell and affect right neighbor if it is 1. When clicked on 0, flip the cell only (no neighbors).
- **g2**: When clicked on 0, flip the cell and affect left and right neighbors if they are 1. When clicked on 1, flip the cell and affect left and right neighbors if they are 0.

### Validation
Always verify rules against observed transitions in error records (e.g., E→1 for g1 on 0, H→0 and I→0 for g3 on 1).


## Transition Rule Evidence

## Transition Rule Evidence

[Link to references/transition-rule-evidence.md for detailed examples of rule application]