# Predict g2 Click Effect for Instance P01

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell (button F) with value 1 in a 3x3 grid.

## Possible Strategies
Apply the glyph-specific rule for g2: when a g2 cell is clicked, flip the clicked cell and its right neighbor (if within bounds). This rule is derived from multiple observations in retrieved skills.

## Retrieved Lessons
- **state-prediction-p01-h18** confirms that g2 always flips the clicked cell and its right neighbor (if within bounds).
- **state-prediction-p01-h16** shows that clicking g2 with value 1 flips the cell and its right neighbor, while g2 with value 0 has uncertain behavior.
- **state-prediction-p01-h11** suggests edge-based neighbor behavior, but this is overridden by the more consistent rule from h18.

## Execution Checklist
1. **Identify the clicked cell**: Button F (row 2, column 3) with glyph g2 and value 1.
2. **Apply the g2 rule**: Flip the clicked cell (F) and its right neighbor (if within bounds).
   - Since F is in column 3, the right neighbor is out of bounds.
   - Only flip the clicked cell (F) from 1 → 0.
3. **Update the board state**:
   - Original board: `011001101` (A=0, B=1, C=1, D=0, E=0, F=1, G=1, H=0, I=1)
   - After flip: F becomes 0, all other cells remain unchanged.

## Cautions
- This rule assumes no chained reactions and applies changes simultaneously using the original board state.
- The rule for g2 is consistent across observations, but edge cases (e.g., column 3) require boundary clipping.
- No evidence supports neighbor effects for g2 when the clicked cell is 0.

Current observations and environment feedback always override this skill.