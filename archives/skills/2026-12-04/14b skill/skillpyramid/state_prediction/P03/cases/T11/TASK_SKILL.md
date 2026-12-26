# Glyph Click State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g1, g2, or g3) with value-dependent neighbor effects, based on pre-defined rules and observed patterns.

## Possible Strategies
Apply glyph-specific transition rules based on the clicked cell's value, modifying neighbors while preserving the original board state for simultaneous updates. Use the following rules:
- **g1**: When value is 1, toggle itself, right neighbor, and down neighbor (if within bounds).
- **g2**: When value is 1, toggle itself and left/up neighbors (if within bounds).
- **g3**: Toggle itself regardless of value, with no neighbor effects.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Confirmed that g1 toggles itself, right, and down when value is 1.
- **state-prediction-p03-h08**: Observed that g1 toggles itself, right, and down when value is 1.
- **state-prediction-p03-h15**: Confirmed g1 toggles itself, right, and down when value is 1.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) with glyph g1 and value 1.
2. **Apply g1 rule for value 1**:
   - Toggle the clicked cell (H) from 1 → 0.
   - Toggle the right neighbor (I) from 1 → 0.
   - Toggle the down neighbor (non-existent, so no change).
3. **Clip changes at board boundaries**: No out-of-bounds toggles.
4. **Apply all changes simultaneously** using the original board state before the click.

## Cautions
- Ensure no assumptions about untested cases (e.g., g1 on 0, g2 on 0).
- Rules apply independently of the goal and remaining clicks.
- Neighbor effects are value-dependent and glyph-specific.

Current observations and environment feedback always override this skill.