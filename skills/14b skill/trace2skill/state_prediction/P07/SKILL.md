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

Return one JSON object with a nine-character binary next_state string. **Always cross-check neighbor state transitions** even when glyphs differ.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


### Reference: Glyph Rule Details
See [references/glyph-rules.md](references/glyph-rules.md) for precise rule definitions with boundary examples.


## Ensure Comprehensive Glyph Testing

- **Test all glyphs**: Verify that each glyph (g1, g2, g3) is clicked in both 0 and 1 states across different positions (including edges/corners) to fully determine their rules.
- **Boundary validation**: Explicitly check how rules behave at board edges (e.g., corner cells have fewer neighbors) to avoid assuming uniform behavior.
- **Incomplete testing**: If a glyph is never clicked or tested in both states, its rules remain undetermined (as seen in H02's g3 failure).


## Validation Checkpoints

1. **Verify clicked cell's pre-click value** (0/1) before applying rules.
2. **Check board boundaries** for neighbor operations (e.g., left of A or right of I has no effect).
3. **Compare predicted state** with historical transitions in the input records to confirm rule consistency.
4. For g3, explicitly check if a neighbor (left for 1, no neighbor for 0) exists before modifying it.
5. Confirm no other cells change except those specified by the glyph's rule.
6. Boundary clipping: Do not modify cells outside the 3x3 grid.


## Glyph Transition Rules

### g1
- **Clicked value = 1**: Flips only the clicked cell. *Evidence: H08 Step 3 (G clicked from 1→0, no neighbor changes)*
- **Clicked value = 0**: Insufficient evidence to determine behavior. Must check additional observations or state uncertainty.

### g2
- **Clicked value = 1**: Flips the clicked cell and its right neighbor (if in bounds). *Evidence: H06 Step 1 (H clicked from 1→0, I flipped from 1→0)*
- **Clicked value = 0**: Flips only the clicked cell. *Evidence: H06 Step 2 (H clicked from 0→1, no neighbor changes)*
- **Note**: Edge cases (e.g., cell I with no right neighbor) may have inconsistent behavior.

### g3
- **Clicked value = 1**: Flips the clicked cell and its left neighbor (if in bounds). *Evidence: H01 Step 2 (B clicked from 1→0, A flipped from 0→1)*
- **Clicked value = 0**: Flips only the clicked cell. *Evidence: H01 Step 4 (B clicked from 0→1, no neighbor changes)


## File references/glyph-rules.md

---
name: glyph-rules
description: Detailed transition rules for g1, g2, g3 with boundary examples
---

## Glyph Transition Rules

### g1: Self-flip only
- Clicking any g1 cell always flips the clicked cell (0→1 or 1→0)
- No neighbor effects
- Example: Clicking C (g1) on 1 flips it to 0, no other changes

### g2: Right-neighbor flip on 1
- If clicked cell is 1: flip self and right neighbor (if exists)
- If clicked cell is 0: only flip self
- Boundary: No effect on right neighbor if at column 3
- Example: Clicking F (g2) on 1 flips F (col 3) and no right neighbor

### g3: Left-neighbor flip on 1
- If clicked cell is 1: flip self and left neighbor (if exists)
- If clicked cell is 0: only flip self
- Boundary: No effect on left neighbor if at column 1
- Example: Clicking B (g3) on 1 flips B and left neighbor A

