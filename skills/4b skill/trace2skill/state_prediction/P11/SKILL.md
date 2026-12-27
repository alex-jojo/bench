---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.

When analyzing transitions:
1. Check the original state of the clicked cell
2. Identify the stencil (neighbors) affected by the glyph
3. Apply neighbor_table_00_01_10_11 using original values
4. Verify positional effects (corner, edge, center) on rule application

**Stencil position check**: When applying rules for g3, verify if the clicked cell is on an edge (A, C, G, I) or center (E). Edge cells affect only adjacent cells, while center cells affect all neighbors.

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
- **g1**: Flips the clicked cell. If clicked on 1, also flips right and down neighbors (if within bounds).
- **g2**: Flips the clicked cell only. No neighbor effects.
- **g3**: Flips the clicked cell. If clicked on 1, also flips right neighbor (if within bounds).

### Application rules
1. Check the clicked cell's state (0/1) before applying the rule.
2. For g1, only flip right and down neighbors when the clicked cell was 1.
3. For g2/g3, no neighbor changes regardless of cell state.

### Neighbor Table
Use neighbor_table_00_01_10_11: (clicked, neighbor) = 00 → 0, 01 → 1, 10 → 0, 11 → 1.



### Positional Effects
- For g3, effects depend on cell position: edge cells (A, C, G, I) only flip the clicked cell; center cell (E) flips clicked cell and all four neighbors.
- For g1/g2, boundary clipping applies (e.g., G has no right neighbor).

### Rule Validation
Verify rules against observed transitions from failure memories. For example:
- g2 on D (edge) flips D and E; g2 on E (center) flips E only.
- g3 on H (edge) flips H and I; g3 on E (center) flips E, H, D, F, G.


## Reference: Transition Rule Evidence

## transition-rule-evidence.md

### g3 position-dependent rules
- Clicking g3 on edge cells (A, C, G, I) only flips the clicked cell.
- Clicking g3 on center cell (E) flips the clicked cell and all four neighbors.
- Clicking g3 on edge cells (H, D, F, B) flips the clicked cell and one adjacent neighbor (right for H, left for D, right for F, right for B).

### g1 boundary behavior
- Clicking g1 on G (edge) flips G only; no down neighbor.
- Clicking g1 on E (center) flips E and down neighbor (F).

### g2 edge behavior
- Clicking g2 on D (edge) flips D and E; clicking g2 on E (center) flips E only.