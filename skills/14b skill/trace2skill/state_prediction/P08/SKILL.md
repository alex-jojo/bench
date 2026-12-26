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

Before clicking a cell, compare its current value to the goal state. Only click cells that differ from the goal to avoid disrupting progress.

## Detailed Rule Examples
Refer to [references/glyph-rule-examples.md](references/glyph-rule-examples.md) for observed transition patterns, including:
- g1 flipping self and down neighbor when clicked as 0
- g3 flipping self and right neighbor when clicked as 0
- g2 flipping self when clicked as 0

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts. For each glyph, infer: (1) which cells change, (2) conditions based on the clicked cell's original value (0/1), and (3) how the rule applies at board boundaries. Check whether the clicked cell is 0 or 1 before the click—same glyphs may have different effects based on this value. Use the inferred rules to predict the complete board after one specified click on a new board. The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals. Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Ground each claim in the supplied observations. If a glyph has no observed interactions, explicitly state that its rules cannot be inferred from the available data. Avoid assuming behavior not supported by evidence.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.

### Glyph Transition Rules

Each glyph has specific behavior based on the clicked cell's original value and neighbors:

- **g1**:
  - If clicked on 0: Flip the clicked cell and its **down** neighbor (if within bounds) (observed in H09: clicking B (g1=0) flipped B and E).
  - If clicked on 1: Flip the clicked cell **only** (observed in H16: clicking E (g1=1) flipped E only).

- **g2**:
  - If clicked on 0: Flip the clicked cell **only** (observed in H09: clicking G (g2=0) flipped G only).
  - If clicked on 1: Insufficient evidence to determine behavior (no observations in H09).

- **g3**:
  - If clicked on 0: Flip the clicked cell and its **right** neighbor (if within bounds) (observed in H09: clicking A (g3=0) flipped A and B; clicking H (g3=0) flipped H and I).
  - If clicked on 1: Flip the clicked cell **only** (observed in H09: clicking H (g3=1) flipped H only).

Always check the original board state before applying changes, as all updates happen simultaneously based on pre-click values. Clip at boundaries: ignore out-of-bounds neighbors (e.g., clicking I has no down/right neighbors).

Apply rules simultaneously using the original board state. Clip at boundaries: do not assume neighbors exist beyond the 3x3 grid. For example, clicking I (bottom-right corner) has no down/right neighbors.

### Handling Insufficient Data
If a glyph (e.g., g2 in this case) has no observed interactions in the recorded attempts, explicitly state that its transition rules cannot be inferred from the available data. Avoid assuming behavior not supported by evidence.

### Observed vs. Possible Effects
For glyphs with observed interactions (e.g., g1 and g3 toggling the clicked cell), document the confirmed behavior but note that the rules may allow for unobserved neighbor effects. The absence of neighbor changes in the data does not rule out their possibility in other contexts.


## File references/glyph-rule-examples.md

---
name: glyph-rule-examples
description: Observed transition patterns for g1, g2, g3
---

## Glyph Transition Examples

### g1 Behavior
- **Clicked as 0**: Flips self and down neighbor (e.g., clicking B (g1=0) flipped B and E in H09)
- **Clicked as 1**: Flips only self (e.g., clicking E (g1=1) flipped E only in H16)

### g2 Behavior
- **Clicked as 0**: Flips only self (e.g., clicking G (g2=0) flipped G only in H09)
- **Clicked as 1**: No observed behavior (requires further testing)

### g3 Behavior
- **Clicked as 0**: Flips self and right neighbor (e.g., clicking A (g3=0) flipped A and B in H09; clicking H (g3=0) flipped H and I in H09)
- **Clicked as 1**: Flips only self (e.g., clicking H (g3=1) flipped H only in H09)

