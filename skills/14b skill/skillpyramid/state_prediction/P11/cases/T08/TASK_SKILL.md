# Predict Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a specific cell with a given glyph and initial value, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the board state
2. Apply the glyph-specific rule based on the cell's value (0 or 1)
3. Use the cell-toggle-self operation for the core value inversion
4. Apply neighbor transformations if specified by the glyph rules

## Retrieved Lessons
- **cell-toggle-self**: Provides base logic for toggling cell values (0↔1) independently of neighbors
- **state-prediction-p11-h04**: Contains shared toggle operations for glyphs g1, g2, and g3 with neighbor interaction rules
- **state-prediction-p11-h08**: Demonstrates reuse of cell-toggle-self for P11 instances with glyph-specific neighbor rules

## Execution Checklist
1. Parse the initial board state "110110110" as positions A-I
2. Identify the clicked cell (B) and its value (1)
3. Determine the glyph of the clicked cell (g1)
4. Apply the rule for g1 when clicked on value 1:
   - [reuse skill: cell-toggle-self | when: clicked cell is 1 | provides: toggle self]
   - No neighbor transformations specified for this case
5. Update the board state with the toggled value at position B
6. Leave all other cells unchanged
7. Output the new board state as a string of 9 digits

## Cautions
- No neighbor transformations are specified for g1 when clicked on 1
- Rules for untested cases (e.g., g1 on 1) should not be assumed
- Always use original board state values for simultaneous updates
- Boundary checks are not needed for this specific case

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: cell-toggle-self | when: the workflow needs cell-toggle-self | provides: Toggle the clicked cell's value (0↔1) independently of neighbors]