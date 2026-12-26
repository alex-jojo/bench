# Glyph Transition Prediction for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for Instance P05 by applying glyph-specific rules to clicked cells, considering their pre-click value and board boundaries.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using the original board state for simultaneous updates. For g3 cells with value 1, toggle the cell and its right neighbor (if within bounds).

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirms that clicking a g3 cell with value 1 toggles itself and the cell to the right (if within bounds).
- **state-prediction-p05-h09**: Generalizes state transition rules for multiple glyphs, emphasizing simultaneous updates and boundary clipping.

## Execution Checklist
1. **Identify clicked cell**: D (row 2, column 1) with glyph g3 and pre-click value 1.
2. **Apply g3 rule for value 1**: Toggle the clicked cell (D) and its right neighbor (E).
3. **Clip at board boundaries**: Both D and E are within bounds (row 2, columns 1 and 2).
4. **Update board state simultaneously**:
   - Original board: 001111011 (A=0, B=0, C=1, D=1, E=1, F=1, G=0, H=1, I=1)
   - Toggle D (1→0) and E (1→0)
   - New board: 001001011 (A=0, B=0, C=1, D=0, E=0, F=1, G=0, H=1, I=1)

## Cautions
- Ensure changes are applied to the original board state simultaneously.
- Boundary clipping is required for edge cells (e.g., rightmost column).
- No chained clicks or propagation beyond the immediate neighbors.
- Rules for untested scenarios (e.g., g3 cells with value 0) are not applicable here.

Current observations and environment feedback always override this skill.