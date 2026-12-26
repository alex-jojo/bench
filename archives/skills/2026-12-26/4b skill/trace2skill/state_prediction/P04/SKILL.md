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



### Glyph Rules
- **g1**: Flips its own cell only. No neighbor effects.
- **g2**: Flips its own cell and affects the **right neighbor** (if exists).
- **g3**: Flips its own cell and affects the **left neighbor** (if exists) when clicked on 0; flips itself to 0 with no neighbors when clicked on 1.

### Boundary Handling
Stencils are applied strictly within board limits. Cells on edges only affect valid neighbors (e.g., G (row 3, col 1) affects D (row 2, col 1), not row 4).

**Key Rule Application**: The glyph's effect depends on the clicked cell's original value (0/1) and its position. Changes to the clicked cell and neighbors are applied simultaneously using the board's state before the click.

### Stencil Validation
When applying rules, confirm affected neighbors by:
1. Checking grid boundaries (no out-of-bounds neighbors)
2. Using the clicked cell's position to determine left/right/down/up neighbors
3. Applying rules only to cells within the 3x3 grid

### Transition Rule Evidence
[references/transition-rule-evidence.md]

- [Transition Rule Evidence](references/transition-rule-evidence.md)

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.



**Critical Consistency Check**: For each glyph, transition rules must apply identically across all positions. If observed differences exist, re-examine the transition logic for position-dependent effects.

**Key Constraints**
- Always check the clicked cell's original state (before click)
- Neighbors are evaluated using their original values
- Use neighbor_table_00_01_10_11 for neighbor updates
- Apply all changes simultaneously using the original board
- Board boundaries clip but keep every other cell unchanged

### State-Dependent Transition Rules
For each glyph, the transition rule depends on whether the clicked cell was 0 or 1 before the click. For example:
- g1: Flips its own cell only, regardless of initial value.
- g2: Flips its own cell and affects the **right neighbor** (if exists) when clicked on 0; flips itself to 0 with no neighbors when clicked on 1.
- g3: Flips its own cell if clicked on 0; affects left and down neighbors (if exists) when clicked on 0; flips itself to 0 with no neighbors when clicked on 1.

### Neighbor Table Rules
For each glyph, use neighbor_table_00_01_10_11 entries:
- g1: [0,0,0,0] (no neighbors)
- g2: [1,1,0,0] (right neighbor only when clicked is 0)
- g3: [0,0,1,1] (left neighbor only when clicked is 1)

### Check Pre-Click Value
Always verify if the clicked cell is 0 or 1 before applying the glyph's rule. This determines how neighbors are updated.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Evidence-based rules for g1, g2, g3 glyphs

## Transition Rule Evidence

### Required Testing
- Click g3 cells to determine transitions.
- Test g1 and g2 on both 0 and 1 states.
- Verify if rules change based on original cell value.

### Example Scenarios
1. Click g3 (0) and observe changes.
2. Click g1 (1) and check if it flips or remains.
3. Compare transitions for g2 (0) vs g2 (1).

