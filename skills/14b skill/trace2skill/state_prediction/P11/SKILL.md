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


### Glyph Transition Rules (Observed)
- **g1**: Flips self **only if clicked cell was 1** (observed in H10 Step 2: F (g1) changed from 1→0). No data exists for g1 clicked on 0.
- **g2**: Flips self **only if clicked cell was 0** (observed in H10 Steps 4-6: D (g2) and C (g2) changed from 0→1). No data exists for g2 clicked on 1.
- **g3**: Always flips self regardless of initial state (observed in H10 Steps 1,3,5 and H02 success records). No neighbor changes observed across all success records.

### Critical Validation Checkpoints
1. Verify the clicked cell's pre-click value before applying any rule.
2. Confirm that **no neighbor cells** are modified for any glyph.
3. Ensure boundary cells (e.g., I, A, G) follow the same rules as internal cells.


### Strategic Click Selection
Prioritize cells that directly address goal discrepancies. For example, if the goal requires B=1 but it's currently 0, clicking B (g1) should be considered even if other cells were previously clicked.

### Neighbor Effect Consideration
While the public rules mention potential neighbor effects, all observed transitions only modified the clicked cell. Current evidence does not confirm neighbor interactions for g1/g2/g3, but this possibility should be tested in future observations.

### Efficient Click Budget Use
After each click, verify which discrepancies remain in the goal state. Avoid exhausting clicks on cells that do not resolve mismatches (e.g., clicking E twice when it was already correct in the final state).


## Validate Value-Dependent Rules
- For each glyph, create a 2x2 truth table showing:
  | Clicked Value | Neighbor Value | Final Neighbor Value |
  |---------------|----------------|----------------------|
- Test both 0→1 and 1→0 transitions for each glyph
- Note if rules differ based on clicked cell's original value



## Analyze Glyph-Specific Neighbor Patterns
- For each glyph, explicitly test neighbor effects at all board positions (corner, edge, center)
- Compare transitions when clicking 0 vs 1 values for the same glyph
- Document position-dependent rules (e.g., g2 affects down-right neighbor only when clicked at (2,1))
- Validate boundary behavior: diagonal neighbors at edges should only update valid cells (e.g., clicking (2,1) affects (3,2) but not (3,1))

