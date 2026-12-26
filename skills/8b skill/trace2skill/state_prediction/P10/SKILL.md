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
- **g1**: Flip the clicked cell and its right neighbor if value is 0; flip only the clicked cell if value is 1.
- **g2**: Flip the clicked cell and its left neighbor if value is 1; flip the clicked cell and its right neighbor if value is 0.
- **g3**: Flip the clicked cell and its left neighbor if value is 0; flip only the clicked cell if value is 1.

### Critical Workflow
1. Check clicked cell's state (0/1) using original board.
2. Apply glyph-specific rules with neighbor interactions based on clicked value.
3. Use neighbor_table_00_01_10_11 with original values for neighbor updates.
4. Clip boundary interactions; keep other cells unchanged.

#### Validation Steps
- Verify clicked cell flips according to its value.
- Confirm neighbor interactions match stated rules (e.g., g3's left neighbor toggle only when value is 0).
- Cross-reference with [transition-rule-evidence.md](references/transition-rule-evidence.md) for state-dependent patterns.


> *See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of state-dependent transitions.*


## References

## references/transition-rule-evidence.md

### g3 Neighbor Interaction Evidence
- Clicking g3(0) at edge positions (e.g., A) toggles itself only.
- Clicking g3(0) at center positions (e.g., E) toggles itself and adjacent cells.
- No consistent pattern observed for g3(1) neighbor interactions.

### Validation Checklist
- Always record full board states before/after clicks.
- For g3, prioritize clicks on 0-value cells to isolate neighbor effects.
- When in doubt, assume neighbor interactions are position-dependent but not state-dependent.

## File references/transition-rule-evidence.md

## Transition Rule Examples from H01

### g3 Behavior
- Clicking I (g3, value 1) toggles only itself (to 0), no effect on H.
- Clicking I (g3, value 0) toggles itself (to 1) and H (to 1).
- Clicking I (g3, value 1) again toggles only itself (to 0), no effect on H.

### g2 Behavior
- Clicking E (g2, value 1) toggles itself (to 0) and G (to 0).
- Clicking E (g2, value 0) toggles only itself (to 1).

