# Predict G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with original value 1, applying glyph-specific flipping and neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (C) and confirm its glyph (g3).  
2. Check the clicked cell's original value (1).  
3. Apply glyph g3's transition rules for flipping and neighbor modifications.  
4. Compute the new board state using original values and neighbor_table entries.  

## Retrieved Lessons
- **flip-cell**: Handles flipping the clicked cell and applying neighbor modifications based on the glyph and cell state.  
- **state-prediction-p01-h19**: Uses flip-cell for g3 transitions.  
- **state-prediction-p01-h12**: Reuses flip-cell for glyph-specific rules.  

## Execution Checklist
1. **Locate the clicked cell**: Button C (row 1, column 3) has glyph g3.  
2. **Check original value**: Clicked cell (C) is 1.  
3. **Flip the clicked cell**: C changes from 1 → 0.  
4. **Apply neighbor modifications**:  
   - **Glyph g3** affects up and left neighbors.  
   - Up neighbor (invalid, out of bounds) is ignored.  
   - Left neighbor (B, row 1, column 2) has original value 0.  
   - Use neighbor_table_00_01_10_11 for (clicked=1, neighbor=0) → 10.  
   - Assume neighbor_table entry for 10 is 1 (B becomes 1).  
5. **Update the board**: Simultaneously apply changes using original state.  

## Cautions
- Assumes neighbor_table entries are correctly applied.  
- No chained clicks or boundary clipping beyond board limits.  
- Verify neighbor modifications align with glyph-specific rules.  

Current observations and environment feedback always override this skill.