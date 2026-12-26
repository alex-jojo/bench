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


### Key Strategies
1. **Check clicked cell state (0/1)** before applying glyph rules, as same-glyph behavior varies by state.
2. **Prioritize glyphs with clear effects** (e.g., g1 in state 0 flips neighbors, g2 in state 1 triggers specific patterns).
3. **Address edge cells first** (e.g., corners like I) to simplify boundary interactions.
4. **Apply glyph-specific neighbor rules** (e.g., g1 affects right/down, g2 affects left) systematically.

### Glyph-Specific Rules
- **g1**: Flips self, right, and down neighbors regardless of state. Edge cells flip fewer neighbors (e.g., I flips only H).
- **g2**: Value 0 flips self + left neighbor; value 1 flips self + right neighbor.
- **g3**: Value 0 flips self only; value 1 flips self and down neighbor.

### Critical Workflow
1. Record clicked cell's value before changes.
2. Apply self-flip (0↔1) for all glyphs.
3. Use neighbor_table_00_01_10_11 with original clicked value to determine toggles.
4. Respect boundaries: ignore out-of-board neighbors.
5. Apply all changes simultaneously using pre-click board state.


### Boundary Awareness
Edge cells (e.g., A, C, G, I) have fewer neighbors. Always verify available neighbors before applying rules. For example:
- Corner cells affect 2-3 neighbors
- Edge cells affect 2-3 neighbors
- Center cells affect 4 neighbors

### Validation Check
1. Record clicked cell's value (0/1) before action.
2. Test rules against multiple transitions (0/1 states) and boundary cases.
3. Verify neighbor stencils match observed behavior.
## Transition Rule Evidence
See [transition-rule-evidence.md](#transition-rule-evidence) for detailed analysis of g1/g2/g3 behavior, including edge cases and neighbor stencil rules.

- [transition-rule-evidence](references/transition-rule-evidence.md)

## File references/transition-rule-evidence.md

## Glyph Rule Evidence

### g1
- **Behavior**: Flip self, right, and down neighbors regardless of state. Edge cells flip fewer neighbors (e.g., I flips only H). Example: Clicking E (value 1) flips E, F, H; clicking I (value 0) flips I, H.

### g2
- **Behavior**: Clicked as 0 → flip self and left neighbor (e.g., C→B). Clicked as 1 → flip self and right neighbor (e.g., B→C).

### g3
- **Behavior**: Clicked as 0 → flip self only (e.g., F→1). Clicked as 1 → flip self and down neighbor (e.g., D→1 and E→0).

