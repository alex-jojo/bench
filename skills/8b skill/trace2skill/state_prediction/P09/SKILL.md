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


### Glyph Transition Rules
- **g1**: When clicked is 0 → flip self and right neighbor; when clicked is 1 → flip self and left neighbor (edge clipping applies)
- **g2**: When clicked is 0 → flip self, left, and up neighbors; when clicked is 1 → flip self and right neighbor
- **g3**: Always flip self only (no neighbor interactions)

### Critical Workflow
1. Verify clicked cell's value (0/1) using original board state
2. Apply glyph-specific rules based on clicked value and position
3. Clip neighbor interactions at boundaries
4. Use neighbor_table_00_01_10_11 to resolve neighbor updates
5. Apply all changes simultaneously using original board state


### Validation Checklist
1. Record pre-click board state
2. Check clicked cell's value (0/1) and glyph
3. Apply rules using original board values
4. Clip non-existent neighbors at boundaries
5. Verify 2x2 neighbor_table_00_01_10_11 for ambiguous updates
6. Test edge/interior positions for boundary behavior


## References

### [references/transition-rule-evidence.md](references/transition-rule-evidence.md)
Detailed analysis of glyph rules derived from observed transitions, including state-dependent neighbor interactions and boundary behavior.

## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- **0 state**: Flip self and right neighbor (clip at edges)
- **1 state**: Flip self and left neighbor (clip at edges)

### g2
- **0 state**: Flip self, left, and up neighbors
- **1 state**: Flip self and right neighbor

### g3
- **0 state**: Flip self only
- **1 state**: Flip self only

**Evidence**: H14 confirmed g3 only affects self. State-dependent neighbor rules for g1/g2 derived from repeated observations.

