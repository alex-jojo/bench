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

### Application Steps
1. Identify the clicked cell's glyph and its pre-click state (0 or 1).
2. Apply the glyph's rule based on the pre-click state:
   - For g1/g3: Flip the clicked cell only.
   - For g2: Validate transitions in new boards to confirm behavior.
3. Use the original board state for all calculations. Neighbors are clipped at boundaries and unaffected by self-stencils.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

### Confirmed Glyph Rules
- **g1**: Flips only the clicked cell (0→1) regardless of initial state. No neighbor effects.
- **g3**: Flips only the clicked cell (0→1) regardless of initial state. No neighbor effects.
- **g2**: Rule remains unconfirmed; no observed transitions in success records. Further validation required.

### State-Checking and Neighbor Handling
Always check the clicked cell's original value (0 or 1) before applying transitions. Neighbors are clipped at boundaries and unaffected by self-stencils.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Observed rules for g1/g2/g3 based on failure records

## g1 rules
- Click 0: flip clicked cell only (e.g. B→B)
- Click 1: flip clicked cell only (e.g. D→A)

## g2 rules
- Click 0: flip clicked cell only (e.g. A→B)
- Click 1: flip clicked cell only (e.g. G→F)

## g3 rules
- Click 0: flip clicked cell only (e.g. C→C)
- Click 1: flip clicked cell only (e.g. H→I)

## Boundary rules
- Cells on edges only affect existing neighbors
- No chained effects from multiple clicks

