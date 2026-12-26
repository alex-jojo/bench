# Board State Prediction for P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific toggle rules to a clicked cell in the 3x3 grid.

## Possible Strategies
1. Confirm the clicked cell's glyph (g1) and value (1) from observation
2. Apply g1's transition rules based on original board state
3. Calculate new state for clicked cell and affected neighbors

## Retrieved Lessons
- **toggle-cell-value**: Base operation for value changes (0 ↔ 1)
- **state-prediction-p03-h20**: Glyph g1 with value 1 toggles itself, right neighbor, and cell below (if exists)
- **state-prediction-p03-h14**: Glyph-specific neighbor toggles apply simultaneously using original board state

## Execution Checklist
1. **Confirm Clicked Cell**: 
   - Glyph: g1 (button I, row 3, column 3)
   - Value before click: 1
   - Original board state: 000011111 (A=0, B=0, C=0, D=0, E=1, F=1, G=1, H=1, I=1)

2. **Apply Transition Rules**:
   - For g1 with value 1: Toggle cell itself (I), right neighbor (none), and cell below (none)
   - Only cell I is affected due to boundary conditions

3. **Calculate New State**:
   - Toggle cell I (1 → 0)
   - All other cells remain unchanged
   - Final state: 000011110

## Cautions
- **Boundary Handling**: Edge cells only toggle valid neighbors (none for cell I)
- **State Preservation**: All changes based on original board state before click
- **No Neighbor Effects**: Only the clicked cell is modified for g1 with value 1 in this configuration

Current observations and environment feedback always override this skill.