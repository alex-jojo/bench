# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (glyph g1, button F) when the clicked cell value is 0, using glyph-specific transition rules.

## Possible Strategies
1. Identify the glyph type (g1) and value (0) of the clicked cell (F)
2. Apply the rule for g1 when value is 0: toggle self and cell directly below
3. Use original board state for simultaneous updates
4. Clip changes at board boundaries

## Retrieved Lessons
- **cell-toggle**: Core operation to toggle a cell's value (0 ↔ 1)
- **state-prediction-p11-h14**: For g1 with value 0, toggle self and cell below
- **state-prediction-p11-h20**: Confirms g1 with 0 toggles self and cell below

## Execution Checklist
1. **Verify clicked cell**: Confirm button F is g1 and has value 0
2. **Apply g1 rule for 0**: 
   - Toggle F (0 → 1) using [reuse skill: cell-toggle]
   - Toggle cell directly below F (I) using [reuse skill: cell-toggle]
3. **Boundary check**: Ensure I exists (it does, as it's row 3, column 3)
4. **Simultaneous update**: Use original board state (F=0, I=1) to calculate:
   - F becomes 1
   - I becomes 0
5. **Preserve other cells**: All other cells remain unchanged

## Cautions
- Do not assume behavior for untested cases (e.g., g1 with value 1)
- Ensure all changes are applied simultaneously using original state
- Boundary clipping: Only modify cells within the 3×3 grid

Current observations and environment feedback always override this skill.