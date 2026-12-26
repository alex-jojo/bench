# Predict Next Board State for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid based on glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the initial observation.
2. Apply the glyph-specific transition rule based on the cell's original value.
3. Update the board state simultaneously using original values, clipping at boundaries if needed.

## Retrieved Lessons
- **state-prediction-p02-h03** provides instance-specific rules:
  - **g1**: 
    - Value 0 → flip only self.
    - Value 1 → flip self and down neighbor (if in bounds).
  - **g2**: 
    - Value 0 → flip self and down neighbor.
    - Value 1 → flip only self.
  - **g3**: 
    - Value 1 → flip only self.
    - Value 0 → no effect (untested).
- **state-prediction-p02-h07** provides alternative rules but conflicts with h03 for g1. h03 is prioritized as it's instance-specific and aligns with the given task.

## Execution Checklist
1. **Parse initial board state** "000110101" into cells A-I:
   - A:0, B:0, C:0, D:1, E:1, F:0, G:1, H:0, I:1.
2. **Identify clicked cell**: A (row 1, column 1) with glyph g1 and value 0.
3. **Apply g1 rule for value 0**: Flip only the clicked cell (A).
4. **Update board state**:
   - A:0 → 1.
   - All other cells remain unchanged.
5. **Final board state**: "100110101".

## Cautions
- **g1 rules** may vary based on position (e.g., edge vs. center), but current data supports flipping only self for value 0.
- **Boundary clipping** applies if neighbors are out of bounds (e.g., bottom row has no down neighbor).
- **Unresolved cases** (e.g., g3 on 0) are assumed to have no effect unless further evidence is available.

Current observations and environment feedback always override this skill.