# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 glyph cell, applying transition rules based on the clicked cell's original value and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g1).  
2. Determine the clicked cell's original value (1).  
3. Apply the transition rules for glyph g1: flip the clicked cell and modify affected neighbors based on the original board state.  
4. Update neighbors using the neighbor_table_00_01_10_11 rules for (clicked=1, neighbor=0/1).  

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's value (1 → 0).  
- **state-prediction-p11-h16**: For g1, neighbors are flipped based on their original values when the clicked cell is 1.  

## Execution Checklist
1. **Locate the clicked cell**: F (row 2, column 3) with glyph g1.  
2. **Check original value**: F is 1.  
3. **Flip the clicked cell**: F becomes 0.  
4. **Update neighbors**:  
   - **Up (E)**: Original value 1 → flipped to 0.  
   - **Down (G)**: Original value 1 → flipped to 0.  
   - **Left (E)**: Original value 1 → flipped to 0.  
   - **Right**: Out of bounds, no change.  
5. **Apply simultaneous updates**: Use original board values for all changes.  

## Cautions
- Ensure neighbor boundaries are respected.  
- Avoid chained clicks.  
- Use original board values for calculations.  
- Boundary cells (e.g., F's right neighbor) are unaffected.  

Current observations and environment feedback always override this skill.