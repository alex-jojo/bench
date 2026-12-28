# Predict Glyph Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2, applying flip rules and neighbor modifications based on the clicked cell's original value and glyph.

## Possible Strategies
1. Identify the clicked cell (G) and confirm its glyph (g2).  
2. Check the cell's original value (1).  
3. Flip the clicked cell's value (1 → 0).  
4. Apply neighbor modifications based on glyph g2 rules:  
   - g2 affects **right** and **down** neighbors.  
   - For G (row 3, column 1), only the **right neighbor** (H) is valid.  
5. Use the neighbor_table_00_01_10_11 to update H's value based on (clicked=1, neighbor=0).  

## Retrieved Lessons
- **flip-cell**: Handles cell flipping and neighbor modifications.  
- **state-prediction-p01-h19**: Applies glyph-specific rules for g2.  
- **neighbor_table_00_01_10_11**: Updates neighbors based on (clicked, neighbor) pairs.  

## Execution Checklist
1. **Confirm the clicked cell** is G (row 3, column 1) with glyph g2.  
2. **Check the original value** of G (1).  
3. **Flip G** to 0.  
4. **Identify valid neighbors** for g2: right neighbor H (row 3, column 2).  
5. **Apply neighbor_table_00_01_10_11** for (clicked=1, neighbor=0): H becomes 1.  
6. **Update the board** using the original state before the click.  

## Cautions
- Clip at board boundaries (e.g., down neighbor of G is invalid).  
- Only apply neighbor modifications as defined by the glyph and cell state.  
- Do not chain clicks; apply all changes simultaneously.  
- Verify neighbor values match the neighbor_table_00_01_10_11 logic.  

Current observations and environment feedback always override this skill.