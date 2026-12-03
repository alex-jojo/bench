# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0, applying glyph-specific transition rules and simultaneous state updates.

## Possible Strategies
1. Confirm the clicked cell (I) has glyph g3 and value 0
2. Apply g3 transition rules for 0-state: toggle the cell itself (right edge) 
3. Calculate changes using the original board state
4. Output the new board state

## Retrieved Lessons
- **toggle-cell-value**: Base value flipping operation
- **state-prediction-p10-h18**: Glyph-specific rules for g3 (toggle left neighbor if not on right edge)
- **state-prediction-p10-h11**: Glyph rule application with toggle

## Execution Checklist
- **Verify clicked cell**: Confirm button I has glyph g3 and value 0 (original state: 0)
- **Apply g3 rule**: Since cell is on right edge (column 3), toggle only the clicked cell
- **Simultaneous update**: Apply changes to original board state (100101000)
- **Output result**: New state is 100101001 (only cell I toggled from 0→1)

## Cautions
- Assumes transition rules for g3 0-state are consistent with retrieved skills
- Actual environment may vary; verify with environment feedback
- No neighbor toggling occurs for right-edge g3 cells