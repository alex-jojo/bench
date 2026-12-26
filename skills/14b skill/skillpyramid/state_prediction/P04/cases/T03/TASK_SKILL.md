# Predict Board State After Clicking g2 (Button H)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph (button H) on a 3x3 grid, using observed transition rules for glyph g2 when clicked on value 0.

## Possible Strategies
Apply the glyph-specific rule for g2 when clicked on 0: flip the clicked cell and its right neighbor (if in bounds). Use the original board state for all calculations and clip changes at boundaries.

## Retrieved Lessons
- **state-prediction-p04-h08**: Confirms that g2 cells flipped when 1 affect right and down-left neighbors, but no data for 0.
- **state-prediction-p04-h11**: Explicitly states that clicking g2 on 0 flips self and right neighbor.
- **state-prediction-p04-h20**: Corroborates that g2 on 0 flips self and right neighbor.
- **state-prediction-p04-h18**: Confirms g2 on 0 flips self and right neighbor.
- **state-prediction-p04-h19**: Mentions g2 on 1 flips self and neighbors, but not relevant here.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) with glyph g2 and original value 0.
2. **Apply the g2 rule for value 0**: Flip the clicked cell (H) and its right neighbor (I).
3. **Clip at boundaries**: I is in column 3 (rightmost), so valid.
4. **Use original board state**: 
   - Original board: 010001000 (A=0, B=1, C=0, D=0, E=0, F=1, G=0, H=0, I=0)
   - After flip: H=1, I=1. All other cells remain unchanged.
5. **Compute new board state**: 010001011

## Cautions
- This rule applies only when the clicked g2 cell is 0. No data exists for g2 clicked on 1.
- Changes are applied simultaneously using the original board state; do not chain clicks.
- Boundary clipping is critical (e.g., no right neighbor for column 3).

Current observations and environment feedback always override this skill.