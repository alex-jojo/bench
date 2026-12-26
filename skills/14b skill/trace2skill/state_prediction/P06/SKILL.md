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


## Validation Checkpoints
1. Verify the clicked cell's original value (0/1) before applying rules.
2. Confirm affected cells match the rule's stencil (self, self+right, etc.).
3. Clip changes at board boundaries (no wrap-around).
4. Apply all changes simultaneously using the original board state.

## Learning objective

Recover the state-transition rule for each of the three visible glyphs g1, g2, and g3 from the recorded attempts.
Compare the complete board before and after each click. For each glyph, infer which cells change, the conditions under which they change, and how the rule applies at board boundaries.
Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1.
Use the inferred rules to predict the complete board after one specified click on a new board.
The recorded goal explains the historical attempt. The reusable skill must describe transition rules that also apply to other boards and goals.
Observed transitions in an unsuccessful attempt are evidence of the environment's behavior. Keep repeated clicks and other observations when they help distinguish candidate rules.
Ground each claim in the supplied observations. State uncertainty when the supplied evidence does not identify a rule.
Write the skill in English.


Always check the clicked cell's original value (0 or 1) before applying rules. Apply boundary clipping: ignore out-of-board neighbors. Validate rules against observed transitions in the analysis records.

### Validation Checklist
1. Check clicked cell's pre-click value (0 or 1)
2. Apply glyph-specific rules based on value and position
3. Clip at board boundaries (no wrap-around)
4. Apply changes simultaneously using original board state
5. For g3, note uncertainty until more evidence is available


## Transition Rules

### g1
- **When clicked is 0**: Flip self and right neighbor (if within bounds). Example: Clicking E (0) flips E and F (right). Clicking G (0) flips G only (no right neighbor).
- **When clicked is 1**: Flip self, right neighbor, and down neighbor (if within bounds). Example: Clicking E (1) flips E, F (right), and H (down). Clicking I (1) flips I only (no right or down neighbors). *Note: Conflicting evidence suggests possible variations; further data needed.*

### g2
- **When clicked is 0**: Flip self and left neighbor (if within bounds). Example: Clicking C (0) flips C and B (left). Clicking A (0) flips A only (no left neighbor).
- **When clicked is 1**: Flip self, left neighbor, and down neighbor (if within bounds). Example: Clicking C (1) flips C, B (left), and F (down). Clicking H (1) flips H and G (left), with no down neighbor. *Note: Conflicting evidence; further data needed.*

### g3
- **When clicked is 1**: Flip self only. Example: Clicking B (1) flips B only. Confirmed in steps 3 and 4.
- **When clicked is 0**: No consistent rule observed. Behavior varies by position and pre-click value. Requires additional data for determination.

## Known Uncertainties

**g3 behavior is inconsistent**: Observed conflicting outcomes across positions and contexts (e.g., H11 step 1 vs steps 5/6). Agents must avoid assuming fixed rules for g3 until more data resolves this ambiguity. Refer to [g3-uncertainty.md](references/g3-uncertainty.md) for detailed analysis.

## File references/g3-uncertainty.md

# g3 Uncertainty Analysis

### Conflicting Observations
- H11 Step 1: Clicking g3 cell resulted in flipping self and right neighbor.
- H11 Steps 5/6: Clicking g3 cell resulted in flipping self only.

### Position-Dependent Behavior
- Middle row cells (e.g., F) showed different outcomes than edge cells (e.g., B).
- Pre-click value (0/1) did not consistently determine behavior.

