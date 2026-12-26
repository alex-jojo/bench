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

### Glyph Transition Analysis
1. **Check clicked cell value**: Determine if the clicked cell is 0 or 1 before the click.
2. **Identify affected cells**: For each glyph, note which cells (self, neighbors) change based on the clicked value.
3. **Boundary handling**: Clip effects at board edges; unaffected cells remain unchanged.
4. **Neighbor table lookup**: Use neighbor_table_00_01_10_11 for each (clicked, neighbor) pair to determine final values.
5. **Repeated testing**: Use multiple clicks to isolate value-dependent behaviors (e.g., g3's left neighbor toggle when value=1).

### Glyph-Specific Transition Rules
- **g1**: Value 0 → flip self and all adjacent cells (including diagonals); value 1 → flip self only.
- **g2**: Value 0 → flip self and right neighbor; value 1 → flip self and bottom neighbor.
- **g3**: Value 0 → flip right neighbor and bottom neighbor; value 1 → flip left neighbor and top neighbor. Boundary cells use available neighbors only.

### Critical Workflow
1. Verify clicked cell's value first.
2. Apply value-dependent neighbor rules using original board state.
3. Clip at boundaries (no extrapolation beyond edges).
4. Validate transitions with neighbor_table_00_01_10_11.

### Best Practices
- Use repeated clicks to reverse unintended changes.
- Track state after each click systematically.
- Prioritize glyphs with distinct boundary behaviors.
- Check directional rules against observed transitions in [Transition Rule Evidence](references/transition-rule-evidence.md).


## File references/transition-rule-evidence.md

# Transition Rule Evidence

### g1 Neighbor Behavior
- Clicked as 0: Flips self and all adjacent cells (up, down, left, right, diagonals).
- Clicked as 1: Flips self only.

### g2 Neighbor Behavior
- Clicked as 0: Flips self and right neighbor.
- Clicked as 1: Flips self and bottom neighbor.

### g3 Neighbor Behavior
- Clicked as 0: Flips right and bottom neighbors.
- Clicked as 1: Flips left and top neighbors.

### Boundary Handling
- Corner cells (A, C, G, I) use available neighbors only.
- Edge cells (B, D, F, H) have one fewer neighbor.
- All rules apply to the original board state before the click.

