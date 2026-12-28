# Predict Glyph Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-based cell, applying transition rules for the glyph and original cell state.

## Possible Strategies
1. Identify the clicked cell (C) and its glyph (g3).  
2. Verify the clicked cell's original value (0).  
3. Apply glyph g3's transition rules for a 0-value click.  
4. Compute neighbor modifications using the original board state.  

## Retrieved Lessons
- **flip-cell**: Flips the clicked cell's value (0↔1) and applies neighbor modifications based on the glyph and the cell's original state.  
- **state-prediction-p01-h03**: Applies state transition rules for glyph-based cell flips and neighbor modifications.  
- **state-prediction-p01-h19**: Delegates to flip-cell for core flipping logic.  

## Execution Checklist
1. **Identify clicked cell**: Button C (row 1, column 3) has glyph g3.  
2. **Check original value**: Clicked cell (C) is 0.  
3. **Apply glyph g3 rules**:  
   - Clicked cell (C) flips from 0 → 1.  
   - Neighbors (B and D) are modified based on original values:  
     - B (1) → 0 (flip).  
     - D (0) → 1 (flip).  
4. **Compute new board**:  
   - Original: 1 1 0 0 1 0 0 0 0  
   - After click: 1 0 1 1 1 0 0 0 0  

## Cautions
- Use original board values for neighbor calculations.  
- Ensure stencil definitions for glyph g3 are correctly applied.  
- No chained clicks; apply all changes simultaneously.  
Current observations and environment feedback always override this skill.