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

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


### Critical Workflow
1. **Check clicked cell's original value (0/1)** before applying any rule.
2. For each glyph, determine:
   - How the clicked cell changes (flip/unchanged)
   - Which neighbors are affected (self, up, down, left, right, diagonals)
   - How neighbor values are transformed based on (clicked, neighbor) pairs
3. Apply all changes simultaneously using the original board state.
4. Verify neighbor rules by comparing multiple clicks on the same glyph with different initial states.

### Glyph Transition Rules

- **g1**: Clicking a g1 cell flips itself when 0; flips itself and right neighbor when 1. Boundary cells ignore non-existent neighbors.
- **g2**: Clicking a g2 cell flips itself and left neighbor when 0; flips itself and right neighbor when 1. Boundary cells ignore non-existent neighbors.
- **g3**: Clicking a g3 cell flips itself and left neighbor when 0; flips itself and right neighbor when 1. Boundary cells ignore non-existent neighbors.

Always check the clicked cell's state (0/1) before applying rules. Neighbors are processed using original board values with these neighbor tables:

| Clicked\Neighbor | 0 | 1 | 0 | 1 |
|------------------|---|---|---|---|
| 0                | 1 | 0 | 1 | 0 |
| 1                | 0 | 1 | 0 | 1 |


### Verification Checklist
- Confirm rules apply at boundaries (e.g., edges have fewer neighbors)
- Ensure 0/1 state differences affect neighbor outcomes
- Verify all changes are applied simultaneously using original board state

### Validation Workflow
1. Record pre-click board state.
2. Apply rule based on clicked cell's value (0/1) and glyph.
3. Check neighbor interactions against boundary constraints.
4. Validate rule consistency across multiple clicks.

> **Example**: For a g3 click on a 1-cell, neighbors might flip if their original value differs from the clicked cell's value. Always use the original board state for calculations.

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed glyph behavior patterns.


## Boundary Handling

When applying neighbor rules, clip out-of-bound indices. For example, clicking a corner cell's down-right neighbor has no effect. Always use the original board state for calculations. Corner cells (A, C, G, I) have fewer neighbors; edge cells (B, D, F, H) have 3 neighbors; center cell (E) has 4 neighbors.

## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- Clicking 0: Flips self and down_left neighbor
- Clicking 1: Flips self and up_right neighbor

### g2
- Always flips right neighbor (even at edges)
- Self flips only if adjacent g3 is 1

### g3
- Clicking 0: Flips diagonal neighbors
- Clicking 1: Flips horizontal neighbors

*Evidence from H06: g2's reliable right-neighbor flip and value-dependent interactions*

