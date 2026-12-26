---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.
Cells are ordered A through I, left to right and top to bottom.
The visible layout maps each button to one of the three glyphs.
Return one JSON object with a nine-character binary next_state string.



### Glyph Transition Rules
1. For g1: Flips only the clicked cell (0→1), no neighbors.
2. For g2: If clicked cell is 0, toggle clicked cell and cell above (original values). If clicked cell is 1, toggle both to 0.
3. For g3: Flips only the clicked cell (0→1), no neighbors.

### State Transition Guidelines
- Use original board state before the click
- Neighbor effects depend on (clicked, neighbor) pairs (00, 01, 10, 11)
- Clip at boundaries, ignore out-of-bounds neighbors
- No chained clicks

Example: Clicking g2 on a 0 flips cell and left neighbor to 1; clicking g2 on a 1 flips them to 0.



Neighbor directions are determined by relative position (up, down, left, right). For example, clicking a cell affects its immediate adjacent cells in specific directions based on the glyph and the clicked cell's pre-state.

**Neighbor stencil rules**: For each glyph, define:
- Which neighbors are affected (stencils like down_right)
- How the clicked cell's state (0/1) and neighbor's state influence the update
- Boundary behavior (e.g., 'clip' for out-of-grid neighbors)

**Neighbor Selection Rules**
- Only valid cells (within 3x3 grid) are considered neighbors
- Corner cells have 1 neighbor, edge cells have 2, center has 4
- Diagonal cells are not considered neighbors

**Pre-click Value Check**
- Always verify the clicked cell's value before applying the rule
- 0/1 states determine how neighbors are updated

See references/transition-rule-evidence.md for detailed glyph-specific transition rules.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



### Glyph-specific Rules
- **g1**: Uncertain behavior; requires further observations.
- **g2**: Flips itself and sets neighbors to 1 if they were 0 (based on original values).
- **g3**: Flips itself only; no neighbor changes.

### Key Inference Patterns
- Check the clicked cell's value (0/1) before the click
- Verify the cell's position (corner, edge, center)
- Apply glyph-specific rules consistently across all positions
- Neighbor effects depend on both glyph and cell position
- Repeated observations from failed attempts are critical for rule inference
