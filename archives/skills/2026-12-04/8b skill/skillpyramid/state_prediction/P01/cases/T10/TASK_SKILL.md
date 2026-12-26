# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-based cell with value-dependent transition rules, specifically for glyph g3 when the cell value is 1.

## Possible Strategies
1. Verify the clicked cell's glyph and value using the original board state
2. Apply the specific transition rule for g3 cells with value=1
3. Calculate the new state by toggling the clicked cell and its left neighbor
4. Ensure all changes are applied simultaneously using the original board state

## Retrieved Lessons
- **cell-toggle-rule**: Provides the base value inversion operation (0 ↔ 1) without neighbor effects
- **state-prediction-p01-h12**: Confirms g3 cells with value=1 toggle themselves and the cell to the left
- **state-prediction-p01-h08**: Establishes boundary handling for left neighbor toggling

## Execution Checklist
1. **Verify Clicked Cell**: 
   - Confirm cell B (row 1, column 2) is glyph g3
   - Check original value is 1 (from before: 010010111 → B=1)
2. **Apply Transition Rule**: 
   - For g3 value=1: Toggle cell B and the cell to the left (cell A)
3. **Calculate New Values**: 
   - Cell B (1 → 0)
   - Cell A (0 → 1)
   - All other cells remain unchanged
4. **Simultaneous Update**: 
   - Apply changes using the original board state (010010111)
   - Resulting state: 100010111

## Cautions
- **Value Dependency**: Same glyph may behave differently based on cell value (0 vs 1)
- **Neighbor Interaction**: Only toggle specified neighbors (left for g3 value=1)
- **Boundary Handling**: Ensure left neighbor exists (cell A exists for column 2)
- **State Consistency**: Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.