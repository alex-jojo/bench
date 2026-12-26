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


## Validation Requirements

1. Always check the clicked cell's pre-click value (0/1) and position before applying rules.
2. For g2, verify if a right neighbor exists (e.g., column 3 has no right neighbor).
3. For g3, verify if a left neighbor exists (e.g., column 1 has no left neighbor).
4. Document outcomes for g2's 0-click behavior to resolve uncertainty.
5. Never assume neighbor effects for g1; it only toggles itself.
6. Use observed step transitions (e.g., H14.md steps 2, 4, 5, 6, 7) as evidence for rule validity.

## Critical Workflow Steps

1. Always check the clicked cell's original value (0/1) before applying rules.
2. For g2, apply directional rules based on the clicked cell's original value.
3. Proactively engage all relevant glyphs (including g3) when the goal requires changes to their governed cells.
4. Clip at board boundaries when applying neighbor effects (e.g., column 1 has no left neighbor for g3).

> **Uncertainty Note**: g1's behavior when clicked on 0 remains inconsistent (see H15 Steps 4 and 6). Avoid assuming a rule unless more evidence is available.


## Glyph Transition Rules

### g1 Rule
- Always flips the clicked cell (self) unconditionally, regardless of its original value (0 or 1). No neighbor effects.
- Example: Clicking D (g1, 0→1) or D (g1, 1→0) only affects D.

### g2 Rule
- When clicked cell is 1: Flips the clicked cell and its right neighbor (if in bounds). Example: Clicking H (g2, 1) flips H and I; clicking F (g2, 1) flips F only (no right neighbor).
- When clicked cell is 0: Only flips the clicked cell (no neighbor effect). Insufficient evidence to confirm this behavior; further observation required.

### g3 Rule
- When clicked cell is 0: Only flips the clicked cell (no neighbor effect). Example: Clicking C (g3, 0) flips only C.
- When clicked cell is 1: Flips the clicked cell and its left neighbor (if in bounds). Example: Clicking E (g3, 1) flips E and D; clicking A (g3, 1) flips only A (no left neighbor).

> **Boundary Note**: Neighbor effects are clipped at board edges. For example, clicking I (column 3) with g2 and value 1 flips only I (no right neighbor).