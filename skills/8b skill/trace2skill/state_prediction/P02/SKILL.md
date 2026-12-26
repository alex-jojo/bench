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


**Critical Correction**: Clicking any glyph only toggles the clicked cell's state. No neighbor interactions occur. All changes are isolated to the clicked cell. Do not assume neighbor effects based on glyph type.

### Glyph Transition Rules
- **g1/g2**: Clicking toggles only the clicked cell (0↔1). Neighbors remain unchanged regardless of clicked value.
- **g3**: Clicked 0 → flip self; clicked 1 → flip self and right neighbor (if exists)

### Validation Checklist
1. Check clicked cell's value (0/1) before applying rules
2. Confirm affected cells match stencil patterns
3. Verify boundary clipping behavior
4. Apply all changes simultaneously using original board state

See [transition-rules.md](references/transition-rules.md) for complete specifications and [evidence.md](references/transition-rule-evidence.md) for analysis


## File references/transition-rule-evidence.md

## g1/g2 Neighbor Rule Evidence

### Key Observations:
1. Clicking g2 cell D (value 1) toggled D to 0, with no changes to neighbors A, E, G.
2. Clicking g1 cells F (0→1) and H (1→0) only affected the clicked cell.

### Implication:
Both g1 and g2 follow the same rule: the clicked cell flips (0↔1), and all neighbors remain unchanged. This behavior is consistent across all recorded attempts.

## File references/transition-rules.md

## Glyph Transition Rules

### g1
- Clicked 0: No change
- Clicked 1: Flip self

### g2
- Clicked 0: Flip self
- Clicked 1: Flip self

### g3
- Clicked 0: Flip self
- Clicked 1: Flip self and right neighbor (if exists)

*Rules apply simultaneously using original board state. Boundary cells only affect existing neighbors.*

