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


### Validation Checklist
1. Confirm clicked cell's pre-click value (0/1)
2. Apply rules based on glyph and pre-click value
3. Clip boundary neighbors to the board
4. Preserve every other cell unchanged
5. Verify neighbor updates use original values

### Critical Analysis Steps
- Check clicked cell's value first
- Account for boundary conditions (edge cells have fewer neighbors)
- Use exact neighbor positions from state_order (A-I)
- Apply all changes simultaneously using original board state



## New Section

## Reference Files
For detailed transition rules, see [transition-rule-evidence.md](references/transition-rule-evidence.md)
## Learning objective

## Glyph Transition Rules

### g1
- **0**: Flips self and down-right neighbor (e.g., E→H)
- **1**: Flips self only

### g2
- **0**: Flips self only
- **1**: Flips self and right neighbor (requires verification)

### g3
- **0**: Flips self only
- **1**: Flips self and right neighbor

*Rules apply using original board state. Neighbors: up, down, left, right, and diagonals as defined in the environment.*

## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- **0 → flips self and down-right neighbor** (e.g., E→H in H10)
- **1 → flips self only** (observed in H10 step 2)

### g2
- **0 → flips self only** (e.g., C in H10)
- **1 → flips self and right neighbor** (requires further verification)

### g3
- **0 → flips self only** (e.g., F in H10)
- **1 → flips self and right neighbor** (observed in H10 step 2)

*Rules apply using original board state. Neighbors: up, down, left, right, and diagonals as defined in the environment.*

