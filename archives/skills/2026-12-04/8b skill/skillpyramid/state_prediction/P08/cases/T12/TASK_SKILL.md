# Button Toggle Rule for Glyph g3 (0 Value)  

## Purpose  
Predict the board state after clicking a cell with glyph g3 that has a value of 0, following transition rules that toggle the cell and conditionally affect neighbors.  

## Possible Strategies  
1. **Confirm Glyph and Value**: Verify the clicked cell (H) has glyph g3 and value 0.  
2. **Apply Base Toggle**: Flip the clicked cell's value (0 → 1) using the base toggle operation.  
3. **Neighbor Interaction**: Since the original value was 0, no neighboring cells are toggled (per glyph-specific rules).  
4. **Simultaneous Update**: Apply changes using the original board state to ensure consistency.  

## Retrieved Lessons  
- **toggle-cell-value**: Use the base operation to invert the clicked cell's value.  
- **state-prediction-p08-h15**: Glyph g3 always triggers a toggle, but neighbor changes depend on the original value (1 → toggle neighbors, 0 → no changes).  
- **state-prediction-p08-h08**: For g3, unconditional toggling applies regardless of cell value.  

## Execution Checklist  
- **Input Validation**: Confirm the clicked cell (H) has value 0 and glyph g3.  
- **Cell Toggle**: Invert the value of cell H from 0 to 1.  
- **Neighbor Check**: Skip toggling neighbors since the original value was 0.  
- **Boundary Handling**: Ensure no out-of-bounds cells are affected.  
- **Final State**: Combine the updated cell value with the original state of other cells.  

## Cautions  
- **Glyph Dependency**: Rules for g3 require explicit handling of value-based behavior (toggle cell only when value is 0).  
- **Simultaneous Updates**: Always use the original board state for calculations to avoid chained effects.  
- **No Neighbor Changes**: For g3 with value 0, neighbors remain unchanged.  

Current observations and environment feedback always override this skill.