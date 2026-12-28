# Predict G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a 'g3' glyph on a 3x3 grid, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell (A) and confirm its glyph (g3).  
2. Verify the clicked cell's value (1).  
3. Apply the 'g3' transition rule for a clicked cell value of 1: flip the cell itself (0 ↔ 1) and leave neighbors unchanged.  
4. Compute the new board state using the original values for all cells.  

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's value independently of neighbors.  
- **state-prediction-p11-h16**: For g3, the cell is flipped, and no neighbors are modified.  
- **state-prediction-p11-h07**: Confirms that g3 rules apply uniformly, with no neighbor changes.  

## Execution Checklist
1. **Locate the clicked cell**: A (row 1, column 1) with glyph g3.  
2. **Check cell value**: Original value is 1.  
3. **Apply g3 rule**: Flip the cell from 1 → 0.  
4. **Update neighbors**: No changes to neighbors (D and B).  
5. **Compute new state**:  
   - A = 0  
   - B = 0  
   - C = 0  
   - D = 1  
   - E = 0  
   - F = 1  
   - G = 0  
   - H = 0  
   - I = 1  

## Cautions
- Assumes the neighbor_table_00_01_10_11 follows standard flip rules.  
- No neighbor changes for g3 when the cell is 1.  
- Final board state is computed using the original values for all cells.  

Current observations and environment feedback always override this skill.