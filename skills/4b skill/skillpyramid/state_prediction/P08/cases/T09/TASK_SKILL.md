# Predict Glyph Click Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph `g2` at position G (row 3, column 1) when the board is in the state `011000011` and the clicked cell value is `0`.

## Possible Strategies
1. **Identify the clicked cell** (G) and confirm its glyph (`g2`) and value (`0`).  
2. **Apply the glyph-specific transition rule** for `g2`: flip the clicked cell's value (0 → 1) without modifying neighbors.  
3. **Compute the new board state** using the original board state for simultaneous updates.  

## Retrieved Lessons
- **cell-flip-atomic**: Flipping a cell toggles its value (0 ↔ 1) without affecting neighbors.  
- **state-prediction-p08-h17**: Clicking `g2` flips the cell value and leaves neighbors unchanged.  
- **state-prediction-p08-h08**: All glyphs (`g1`, `g2`, `g3`) flip the clicked cell independently of neighbors.  

## Execution Checklist
1. **Verify the clicked cell**:  
   - Cell `G` (row 3, column 1) has glyph `g2` and value `0`.  
2. **Apply the flip rule**:  
   - Toggle `G` from `0` → `1`.  
3. **Update the board state**:  
   - Original state: `011000011` → New state: `011000111`.  
   - Neighbors (`D` and `H`) remain unchanged.  

## Cautions
- **Boundary clipping**: Ensure no out-of-bounds neighbors are modified.  
- **No chained clicks**: Only the clicked cell is updated.  
- **Terminal reward**: The final state must match the goal for a reward of `1`.  

Current observations and environment feedback always override this skill.