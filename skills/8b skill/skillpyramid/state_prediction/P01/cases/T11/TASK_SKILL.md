# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell, applying the transition rules based on the clicked cell's original value.

## Possible Strategies
1. Identify the clicked cell (button C) and its original value (1)
2. Apply the g3 transition rule: toggle the clicked cell and its left neighbor if the original value was 1
3. Use the original board state for all calculations
4. Generate the new board state with updated values

## Retrieved Lessons
- **toggle-clicked-cell**: Base operation for flipping cell values
- **state-prediction-p01-h14**: Glyph-specific neighbor rules for g3
- **state-prediction-p01-h10**: Transition rules for g1/g2/g3 with neighbor interactions

## Execution Checklist
1. **Verify Clicked Cell**: Confirm button C (glyph g3) with original value 1
2. **Apply Base Toggle**: 
   - Clicked cell (C) value 1 → 0
   - Left neighbor (B) value 0 → 1 (since original clicked value was 1)
3. **Preserve Other Cells**: 
   - A=0, D=1, E=0, F=0, G=1, H=1, I=1 remain unchanged
4. **Generate New State**: 
   - New board state: 0 1 0 1 0 0 1 1 1 → 010100111

## Cautions
- **Original State Requirement**: All calculations use the board state before the click
- **Boundary Handling**: Button B is not on the leftmost column (column 2), so left neighbor exists
- **No Chained Effects**: Only the clicked cell and its left neighbor are modified
- **Glyph Specificity**: g3 rules differ from g1/g2 (no right neighbor toggles for g2)

Current observations and environment feedback always override this skill.