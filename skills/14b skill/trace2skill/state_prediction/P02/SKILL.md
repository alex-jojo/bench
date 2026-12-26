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


- Refer to [references/transition-exceptions.md](references/transition-exceptions.md) for detailed analysis of observed inconsistencies in glyph behavior.
- For detailed examples of neighbor effect analysis, see [transition-rule-evidence.md](references/transition-rule-evidence.md).

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


### Critical Additions
1. **Ensure full glyph coverage**: Test all three glyphs (g1, g2, g3) in attempts to infer complete rules. Prioritize clicking unobserved glyphs like g3 (buttons B, G, I) to gather transition data.
2. **Neighbor effect validation**: For each glyph, test clicks on both 0 and 1 states to observe value-dependent neighbor interactions. Compare pre/post-click states of adjacent cells to infer rules.
3. **Uncertainty documentation**: If rules for unobserved glyphs (e.g., g1 on edge cells) cannot be inferred, explicitly note this uncertainty in the final prediction.


### Neighbor Effect Checklist
- After clicking a button, compare its neighbors' pre/post-values.
- Use the original board state to calculate neighbor updates based on (clicked_value, neighbor_value) pairs.
- Document whether neighbor changes depend on the clicked cell's initial value (0 vs 1).


## Transition Rules

### Glyph-Specific Rules

- **g1**: When clicked, flips the cell **and its diagonally down-right neighbor** (if in bounds) **only if the clicked cell was 1** before the click. (Observed in H18: F=1→0 and I=0→1)
- **g2**: Always flips **only the clicked cell**, regardless of its pre-click value (0 or 1). (Observed in H18: E=0→1 and C=1→0 with no neighbor changes)
- **g3**: When clicked, flips **only the cell** if its pre-click value was 0; flips **the cell and its right neighbor** (if in bounds) if its pre-click value was 1. (Observed in H18: B=0→1 alone, then B=1→0 and C=0→1)

### Application Notes
- Check the clicked cell's value **before** applying rules.
- Changes occur **simultaneously** using the original board state.
- Boundary clips: Do not apply rules beyond the board edges (e.g., no down-right neighbor for row 3 or column 3 cells).

## File references/transition-exceptions.md

---
name: transition-exceptions
description: Analysis of inconsistent glyph behaviors from H05
---

## Observed Exceptions

### g1 Inconsistencies
- **Step 5**: Clicking g1 on F (0) had no effect, contradicting the usual self+down-right-flip behavior for g1 on 0. This may relate to the cell's position (middle row) or interactions with other cells.

### g2 Inconsistencies
- **Step 7**: Clicking g2 on C (0) had no effect, contradicting the usual self-flip behavior for g2 on 0/1 values. This may indicate a boundary condition (e.g., cell position) or an unaccounted neighbor state.

## Resolution Strategy
- For glyphs with exceptions, cross-reference all observations to identify potential conditions (e.g., clicked cell value, position, or neighbor states) that differentiate normal vs. exceptional cases.
- Document exceptions explicitly in rule descriptions and validate candidate rules against them.

## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Examples of neighbor effect analysis for glyphs
---

## Neighbor Effect Patterns

### g1 Example (button F)
**Click on 0 (original state):**
- Clicked cell F (0) → flips to 1
- Neighbor I (1) → becomes 0 (based on 01 rule)

**Click on 1 (original state):**
- Clicked cell F (1) → flips to 0
- Neighbor I (0) → remains 0 (based on 10 rule)

### g3 Example (button B)
**Click on 0 (original state):**
- Clicked cell B (0) → flips to 1
- Neighbor C (0) → remains 0 (based on 00 rule)

**Click on 1 (original state):**
- Clicked cell B (1) → flips to 0
- Neighbor C (0) → becomes 1 (based on 10 rule)

### g2 Example (button E)
**Click on 0 (original state):**
- Clicked cell E (0) → flips to 1
- No neighbor changes (based on 00 rule).

