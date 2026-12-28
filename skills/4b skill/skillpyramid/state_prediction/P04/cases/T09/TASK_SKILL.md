# Predict Glyph State Transitions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a click on a specific glyph (g1, g2, or g3) based on the clicked cell's value and neighbor interactions.

## Possible Strategies
1. Identify the glyph of the clicked cell.  
2. Determine the clicked cell's original value (0 or 1).  
3. Apply the glyph-specific transition rules to the clicked cell and its neighbors.  
4. Update the board state using the original values before the click.  
5. Clip out-of-bounds neighbors and ensure simultaneous updates.  

## Retrieved Lessons
- **Glyph g3 rules**: When clicked and the cell is 0, flip the cell, left neighbor (if exists), and down neighbor.  
- **Boundary handling**: Left/down neighbors are clipped if out of bounds.  
- **Simultaneous updates**: All changes are applied using the original board state.  

## Execution Checklist
1. **Identify the clicked cell's glyph**:  
   - Button A (row 1, column 1) has glyph **g3**.  
2. **Check the clicked cell's value**:  
   - Original value of A is **0**.  
3. **Apply g3 rules for value 0**:  
   - Flip the clicked cell (A) from **0 → 1**.  
   - Flip the **down neighbor** (D) from **1 → 0**.  
   - **Left neighbor** (non-existent) is clipped.  
4. **Update the board using original values**:  
   - A: 0 → 1  
   - D: 1 → 0  
   - All other cells remain unchanged.  
5. **Verify boundary conditions**:  
   - No out-of-bounds neighbors affect the update.  

## Cautions
- **Boundary cases**: Left/down neighbors are clipped if they exceed grid limits.  
- **Glyph-specific rules**: Ensure the correct stencil (e.g., "down" for g3) is applied.  
- **Original values**: All changes are based on the board state **before** the click.  
- **No chained clicks**: Only the clicked cell and its defined neighbors are updated.  

Current observations and environment feedback always override this skill.