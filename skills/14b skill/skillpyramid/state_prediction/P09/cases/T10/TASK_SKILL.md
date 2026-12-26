# Predict Board State for Instance P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g1) in instance P09, applying the transition rules for glyphs.

## Possible Strategies
1. Identify the clicked cell's glyph and original value.
2. Apply the corresponding transition rule for the glyph.
3. Flip the clicked cell and its affected neighbors based on the rule.
4. Ensure simultaneous updates using the original board state and clip at boundaries.

## Retrieved Lessons
- **g1 Rule**: When a g1 cell is clicked and its original value is 1, it flips itself, its right neighbor (if exists), and its down neighbor (if exists). (Evidence: state-prediction-p09-h11, h03)
- **g3 Rule**: When a g3 cell is clicked, it flips itself only, regardless of its original value. (Evidence: state-prediction-p09-h11, h13)
- **g2 Rule**: Insufficient data to determine the rule, but observed cases suggest conditional neighbor flips based on original value. (Evidence: state-prediction-p09-h17)

## Execution Checklist
1. **Identify the clicked cell** (D) and its glyph (g1).
2. **Check the original value** of the clicked cell (1).
3. **Apply the g1 rule**:
   - Flip the clicked cell (D).
   - Flip the right neighbor (E) if it exists.
   - Flip the down neighbor (G) if it exists.
4. **Clip changes at board boundaries**:
   - D (row 2, column 1) has right neighbor E (row 2, column 2) and down neighbor G (row 3, column 1).
5. **Update the board state** using the original values before the click.

## Cautions
- Rules for g2 are not fully determined from the provided data.
- Ensure simultaneous updates using the original board state to avoid chained clicks.
- Boundary checks are critical to prevent out-of-range neighbor flips.

Current observations and environment feedback always override this skill.