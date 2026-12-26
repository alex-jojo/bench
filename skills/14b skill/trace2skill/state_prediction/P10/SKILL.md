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


- When applying rules, always verify neighbor existence before applying stencil operations (e.g., 'left' neighbor for g3 only exists in columns 2-3).

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


### Handling Unobserved Glyphs
If a glyph (e.g., g1) has no observed clicks in the trajectory, its transition rules cannot be inferred and must be marked as undefined.

### Multi-State Observations
For each glyph, observe transitions for both 0 and 1 initial states to fully characterize its rules. Incomplete data (e.g., only g2 clicked on 1) leaves the 0-state behavior undetermined.

### Boundary Clipping for Neighbors
When a rule specifies neighbor effects (e.g., g3 flipping left neighbor on 0-click), boundary positions clip at the board edge. For example, clicking column 1 has no left neighbor, so no flip occurs there.


- **Check the clicked cell's state (0/1) before applying rules**, as the same glyph may behave differently based on this value.
- For glyphs with incomplete data (e.g., g2 when clicked on 1), **state uncertainty explicitly** in rule application.


## Critical Checks for Rule Application

1. **Verify original value**: Always check the clicked cell's value (0 or 1) before applying rules, as the same glyph can have different effects based on this.
2. **Boundary handling**: When applying neighbor rules (e.g., g3's left neighbor), clip at board boundaries (do not wrap around). Left neighbor of column 1 cells (e.g., A, D, G) has no effect.
3. **Neighbor existence**: For any rule specifying neighbors (e.g., 'left'), verify the neighbor exists on the board. If not, that part of the rule does not apply.
4. **Simultaneous updates**: Apply all changes based on the original board state, not intermediate updates.


## Glyph Transition Rules

### g1
- **When clicked on 0 or 1**: Toggles only the clicked cell (no neighbor changes). (Confirmed in H03, H18, H20)
- Neighbor effects are not observed for g1.

### g2
- **When clicked on 0**: Toggles the clicked cell and its **right neighbor** (if within bounds). (Confirmed in H18, H19, H20)
- **When clicked on 1**: Toggles only the clicked cell (insufficient evidence for neighbor changes).

### g3
- **When clicked on 0**: Toggles the clicked cell and its **left neighbor** (if within bounds). (Confirmed in H06, H14)
- **When clicked on 1**: Toggles only the clicked cell (insufficient evidence for neighbor changes).

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Documented evidence for glyph transition rules
---

## Verified Transitions

### g1 Observations
- **Initial State 0**: Click → self flip (no neighbors affected). Example: H18 step 1 (D:0 → 1)
- **Initial State 1**: Click → self flip (no neighbors affected). Example: H20 step 2 (H:1 → 0)

### g2 Observations
- **Initial State 0**: Click → self flip + right neighbor flip. Example: H19 step 4 (G:0 → 1 and H:1 → 0)
- **Initial State 1**: Click → self flip (no neighbor changes). Example: H18 step 2 (E:1 → 0)

### g3 Observations
- **Initial State 0**: Click → self flip + left neighbor flip. Example: H06 step 8 (I:0 → 1 and H:0 → 1)
- **Initial State 1**: Click → self flip (no neighbor changes). Example: H14 step 5 (A:1 → 0)

