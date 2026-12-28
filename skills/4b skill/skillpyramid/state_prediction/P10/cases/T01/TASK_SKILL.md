# Predict G3 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 3x3 grid, applying glyph-specific rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell (C) and confirm its glyph (g3).  
2. Check the clicked cell's original value (1).  
3. Apply g3 transition rules: flip the clicked cell (1 → 0), and flip left/down neighbors if their original value is 0.  
4. Update the board using the original state before the click.  

## Retrieved Lessons
- **cell-flip-operation**: Handles glyph-specific transitions (g3 flips left and down neighbors if their original value is 0).  
- **state-prediction-p10-h08**: Defines g3 rules for neighbor updates.  
- **state-prediction-p10-h09**: Ensures neighbor values are updated based on the original board state.  

## Execution Checklist
1. **Identify the clicked cell**: Confirm it is C (row 1, column 3) with glyph g3.  
2. **Check clicked cell value**: Original value is 1.  
3. **Apply g3 rules**:  
   - Flip the clicked cell from 1 → 0.  
   - Check left neighbor (B, value 1) and down neighbor (F, value 1).  
   - Since both neighbors have original value 1, they remain unchanged.  
4. **Update the board**: Use the original state (111001011) to calculate new values.  

## Cautions
- Assumes neighbor_table rules are consistent with glyph-specific patterns.  
- Requires exact neighbor_table values for accurate prediction.  
- If the clicked cell is 0, left/down neighbors are flipped if their original value is 0.  
- Always use the original board state for simultaneous updates.  

Current observations and environment feedback always override this skill.