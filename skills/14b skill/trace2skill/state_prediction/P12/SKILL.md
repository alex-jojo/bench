---
name: p01-next-state
description: Recover the three glyph rules and predict a board after one specified click.
---

## Task interface

The input gives a 3 by 3 binary board and one button to click.

**Neighbor change detection**: Rules may involve flipping neighbors based on clicked cell's initial state and glyph. Use directional notation (e.g., down, right) to document affected neighbors.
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


### Critical Validation Requirements
1. **Boundary checks**: Verify neighbor positions (e.g., no down neighbor for row 3, no right for column 3)
2. **State pairs**: Use original (clicked, neighbor) values from neighbor_table_00_01_10_11
3. **Exploration**: Interact with all glyphs to confirm rules (g3 requires direct observation)
4. **Inconsistency resolution**: Prioritize recent evidence (e.g., g2's 1-click behavior in step 2 over conflicting step 1)
5. **Rule consistency**: For each glyph, verify identical neighbor effects across all positions when clicked on same value (0 or 1). Positional differences indicate incorrect rule inference.


## Glyph Transition Rules (Synthesized from Conflicting Evidence)

### g1: Conditional Directional Flip
- **Clicked value 0**: Flips the clicked cell and its **down neighbor** (if exists). *Example: Clicking B (row 1, 0) flipped B and E (row 2).*
- **Clicked value 1**: Flips the clicked cell and its **right neighbor** (if exists). *Example: Clicking B (row 1, 1) flipped B and C (column 3).*
- **Boundary note**: Neighbor direction depends on board edges (e.g., no down neighbor for row 3, no right neighbor for column I).

### g2: Value-Driven Neighbor Effects
- **Clicked value 0**: Flips the clicked cell and its **right neighbor** (if exists). *Example: Clicking D (row 2, 0) flipped D and E (column 2).*
- **Clicked value 1**: Flips only the clicked cell. *Example: Clicking E (row 2, 1) flipped only E.*
- **Rule consistency**: Same behavior across all positions for same clicked value.

### g3: Self-Only Flip with Uncertainty
- **Clicked value 1**: Flips only the clicked cell. *Confirmed in H14 and H15.*
- **Clicked value 0**: No observed effect in available data. *Uncertainty: Requires further evidence (e.g., H14/H17).*

## Key Constraints
- **Pre-click value check**: Rules depend on the clicked cell's original state (0 or 1).
- **Simultaneous updates**: All changes apply to the original board state.
- **Boundary clipping**: Neighbors outside the board are ignored (no wrap-around).
