# Predict Board State After Clicking g2 Cell with Value 1  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Apply glyph-specific transition rules for g2 cells with value 1 to predict the board state after a click, considering neighbor interactions and simultaneous state updates.  

## Possible Strategies  
1. **Identify the glyph** of the clicked cell (g2).  
2. **Check the cell's value** (1) before the click.  
3. **Apply the g2 transition rule**: Toggle the clicked cell and its right neighbor (if within bounds).  
4. **Simultaneously update all cells** using the original board state.  

## Retrieved Lessons  
- **cell-toggle-rule**: Toggles the clicked cell's value (0 ↔ 1) without affecting neighbors.  
- **state-prediction-p01-h08**: For g2 cells, if the value is 1, toggle the cell and its right neighbor.  
- **state-prediction-p01-h12**: Confirms neighbor interactions for g2 cells based on pre-click state.  

## Execution Checklist  
1. **Verify the clicked cell's glyph** is g2 (e.g., button E).  
2. **Confirm the cell's value is 1** (before the click).  
3. **Toggle the clicked cell** (E) from 1 → 0 using the original board state.  
4. **Toggle the right neighbor** (F) from 0 → 1 if it exists.  
5. **Leave all other cells unchanged**.  
6. **Ensure all changes are applied simultaneously** using the original board state.  

## Cautions  
- **Boundary behavior**: If the clicked cell is at the rightmost column (e.g., I), skip toggling the right neighbor.  
- **State independence**: The toggle applies regardless of the cell's initial value (0 or 1).  
- **No chained interactions**: All changes are applied simultaneously; no subsequent clicks are triggered.  

Current observations and environment feedback always override this skill.