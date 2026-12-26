# Board Transition Prediction for Glyph-Based Cells

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-based cell, applying value-dependent transition rules and boundary constraints.

## Possible Strategies
1. Confirm the clicked cell's glyph (g1/g2/g3) and pre-click value (0/1)
2. Apply glyph-specific transition rules based on position and value
3. Calculate simultaneous state updates using original board values
4. Clip boundary interactions and maintain unchanged cells

## Retrieved Lessons
- **toggle-cell-value**: Base operation for value flipping (0 ↔ 1)
- **state-prediction-p10-h18**: Glyph-specific rules for g1 (toggle right neighbor if not on left edge)
- **state-prediction-p10-h11**: Value-dependent neighbor interactions for all glyphs
- **state-prediction-p10-h09**: Boundary handling for edge cells (no neighbor toggling)

## Execution Checklist
1. **Identify Glyph**: Confirm clicked cell D is glyph g1
2. **Check Value**: Verify pre-click value is 0 (as stated in task instruction)
3. **Position Analysis**: Determine D is in column 1 (left edge)
4. **Apply Rule**: For g1 on left edge with value 0 - toggle only the clicked cell
5. **Simultaneous Update**: Change D from 0 → 1 using original board state
6. **Boundary Clip**: No neighbor interactions required for left edge
7. **Final State**: New board state is 101111110 (A=1, B=0, C=1, D=1, E=1, F=1, G=1, H=1, I=0)

## Cautions
- Always use pre-click state for calculations
- Edge cells (column 1 or 3) have restricted neighbor interactions
- Value-dependent rules may vary between 0/1 states
- No chained clicks or sequential effects

Current observations and environment feedback always override this skill.