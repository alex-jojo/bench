# Predict Next Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Instance P08 after clicking a cell with a specific glyph and value

## Possible Strategies
Apply glyph-specific transition rules based on the original board state and clicked cell value. For g1, flipping a 0 affects only the clicked cell. For g2, flipping always affects only the clicked cell. For g3, flipping a 1 affects the clicked cell and right neighbor.

## Retrieved Lessons
- From state-prediction-p08-h12: g1 cells with value 0 flip only themselves; g2 cells always flip themselves; g3 cells with value 1 flip themselves and right neighbor
- From state-prediction-p08-h01: g1 cells flip only themselves regardless of value; g2 cells flip themselves if 1 or self+left neighbor if 0
- From state-prediction-p08-h14: All glyphs flip only themselves regardless of value in observed steps

## Execution Checklist
1. Identify the clicked cell (E) and its value (0)
2. Determine the glyph (g1) of the clicked cell
3. Apply the rule for g1 with value 0: flip only the clicked cell
4. Update the board state using original values for all calculations
5. Leave all other cells unchanged

## Cautions
- Conflicting rules exist between retrieved skills for g1 and g2 (some suggest neighbor effects, others don't)
- No evidence of neighbor effects for g1 when value is 0 in the current task's context
- Always use original board state for simultaneous updates
- Boundary clipping applies for edge cells (no out-of-bounds neighbors)

Current observations and environment feedback always override this skill.