# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell I (row 3, column 3) with the initial state "100101000".

## Possible Strategies
1. Identify the clicked cell (I) and its glyph (g3).  
2. Check the cell's original value (0).  
3. Apply g3 transition rules: flip the clicked cell and its left/down neighbors if their original value is 0.  
4. Update the board using the original state before the click.  

## Retrieved Lessons
- **cell-flip-operation**: Handles cell flipping and neighbor effects for g3.  
- **state-prediction-p10-h09**: Delegates to cell-flip-operation for glyph-specific rules.  

## Execution Checklist
1. **Verify the clicked cell** is I (row 3, column 3) with glyph g3.  
2. **Confirm the cell's original value** is 0.  
3. **Apply g3 rules**:  
   - Flip the clicked cell (I) from 0 → 1.  
   - Check left neighbor (H) original value (0) → flip to 1.  
   - Down neighbor (out of bounds) → clipped (unchanged).  
4. **Update the board** using the original state:  
   - New state: 1 0 0 1 0 1 0 1 1 → "100101011".  

## Cautions
- Ensure neighbor effects are applied only to valid cells (clip out-of-bounds).  
- Use the original board state for all calculations.  
- Verify stencil definitions (left/down for g3) match the grid boundaries.  
- No chained clicks; apply changes simultaneously.