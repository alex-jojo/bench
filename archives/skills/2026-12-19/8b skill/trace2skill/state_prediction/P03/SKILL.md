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


## Glyph Transition Rules

- **g1**: Click toggles self only (no neighbor effects)
- **g2**: Click toggles state-dependent neighbors (left/right + opposite diagonal)
- **g3**: Click toggles self only (no neighbor effects)

*Note: All changes apply simultaneously using original board states. Boundary cells only affect valid neighbors.*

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
- **g1**: Flip clicked cell only (self-flip). No neighbor effects.
- **g2**: State-dependent neighbor interaction:
  - If clicked cell is **1**, toggle left and opposite diagonal neighbors
  - If clicked cell is **0**, toggle right and opposite diagonal neighbors
  - Always clip at boundaries
- **g3**: Flip clicked cell only (self-flip). No neighbor effects.

### Verification Checklist
1. Record pre-click state of clicked cell
2. Check clicked cell's value (0/1) before applying rules
3. For g2, identify affected neighbors using stencil patterns
4. Apply neighbor_table_00_01_10_11 based on clicked/neighbor values
5. Preserve other cells unchanged

### Workflow Strategies
1. Prioritize goal-critical cells with neighbor interactions
2. Use adaptive sequencing for complex transitions
3. Apply boundary-aware rules (edge cells have limited neighbors)

**Note**: Assume self-flip for g1/g3 unless neighbor effects are explicitly observed in multiple instances.


## Transition Rule Application

- [transition-rule-evidence](references/transition-rule-evidence.md)

## Transition Rule Application
- **g1**: Clicking 1 flips cell only; clicking 0 has no effect
- **g2**: Clicking 0 toggles right and opposite diagonal neighbors; clicking 1 toggles left and opposite diagonal neighbors
- **g3**: Clicking 1 flips cell only; clicking 0 has no effect
- Always use original board state for calculations. Neighbor interactions depend on both clicked and neighbor values.

## File references/transition-rule-evidence.md

## Glyph Transition Rules

### g1
- **0 → clicked**: Flip self only
- **1 → clicked**: Flip self only (behavior consistent with g3)

### g2
- **0 → clicked**: Flip right and opposite diagonal neighbors
- **1 → clicked**: Flip left and opposite diagonal neighbors

### g3
- **0 → clicked**: Flip self only
- **1 → clicked**: Flip self only

*Note: All changes apply simultaneously using original board states. Boundary cells only affect valid neighbors.*

