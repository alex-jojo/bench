# Predict G2 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 cell with value 0, applying transition rules for the glyph and its neighbors.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (0).  
2. Apply the base-cell-flip rule to toggle the clicked cell's value.  
3. Determine the stencil (neighbors affected by the glyph's rules).  
4. Use the neighbor_table_00_01_10_11 to update affected neighbors based on the original clicked value and neighbor values.  
5. Apply all changes simultaneously using the original board state.  

## Retrieved Lessons
- **base-cell-flip**: Toggles the clicked cell's value between 0 and 1.  
- **state-prediction-p11-h02**: Defines state transitions for glyphs g1, g2, g3, including neighbor rules.  

## Execution Checklist
1. **Locate the clicked cell**: Confirm it is button C (row 1, column 3) with glyph g2.  
2. **Check clicked cell value**: Original value is 0.  
3. **Apply base-cell-flip**: Toggle the clicked cell from 0 → 1.  
4. **Determine stencil**: For glyph g2, neighbors are left (B) and down (D).  
5. **Update neighbors**:  
   - For neighbor B (original value 0): Use neighbor_table_00_01_10_11 with (clicked=0, neighbor=0) → 0.  
   - For neighbor D (original value 0): Use neighbor_table_00_01_10_11 with (clicked=0, neighbor=0) → 0.  
6. **Compute new board state**:  
   - A=0, B=0, C=1, D=0, E=1, F=1, G=0, H=1, I=0.  

## Cautions
- Ensure neighbor stencil matches the glyph's rules (e.g., g2 affects left and down neighbors).  
- Verify that boundary cells (e.g., C in the top-right corner) are clipped correctly.  
- Use the original board state for all calculations to avoid chained updates.  
Current observations and environment feedback always override this skill.