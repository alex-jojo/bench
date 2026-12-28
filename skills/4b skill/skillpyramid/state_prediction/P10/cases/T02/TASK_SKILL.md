# Cell Flip Prediction for g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 3x3 grid, applying cell flips and neighbor effects based on the clicked cell's original value.

## Possible Strategies
1. Identify the clicked cell (C) and confirm its glyph (g3).  
2. Check the clicked cell's original value (0).  
3. Apply the flip rule for g3: flip the clicked cell (0→1), and flip left and down neighbors if their original value is 0.  
4. Use the original board state (100101001) to calculate neighbor updates.  

## Retrieved Lessons
- **cell-flip-operation**: Handles flipping the clicked cell and applying neighbor effects for g3.  
- **state-prediction-p10-h08**: Delegates g3 rules to cell-flip-operation.  
- **state-prediction-p10-h09**: Uses glyph-specific rules for g3.  

## Execution Checklist
1. **Identify the clicked cell**: Button C (row 1, column 3) has glyph g3.  
2. **Check the clicked cell's value**: Original value is 0.  
3. **Apply flip rule for g3**:  
   - Clicked cell (C) flips from 0→1.  
   - Left neighbor (B) was 0 → flip to 1.  
   - Down neighbor (F) was 1 → no change.  
4. **Update the board**:  
   - New state: 1 1 1 1 0 1 0 0 1 → "111101001".  

## Cautions
- Neighbor effects depend on the specific glyph's rules.  
- Ensure the neighbor_table_00_01_10_11 is correctly applied based on the clicked cell's value and neighbor's original state.  
- Use the original board state for all calculations.  
- Current observations and environment feedback always override this skill.