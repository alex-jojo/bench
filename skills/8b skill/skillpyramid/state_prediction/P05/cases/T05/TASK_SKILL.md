# Board State Prediction After Clicking g1 (Value 0)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a cell with glyph `g1` when the clicked cell's value is `0`, following deterministic transition rules.  

## Possible Strategies  
1. **Identify Glyph**: Confirm the clicked cell (B) has glyph `g1`.  
2. **Check Value**: Verify the clicked cell's value is `0` (as given).  
3. **Apply Rule**: For `g1` with value `0`, flip the cell only (no neighbor interactions).  
4. **Boundary Handling**: Ensure no out-of-bounds neighbors are processed.  
5. **Simultaneous Update**: Apply changes using the original board state.  

## Retrieved Lessons  
- **board-transition-rules-g1-g2-g3**: For `g1` with value `0`, only the clicked cell is flipped. Neighbors are unaffected.  

## Execution Checklist  
- **State Check**: Confirm the clicked cell (B) is `g1` and its value is `0`.  
- **Rule Application**: Flip the clicked cell (B) from `0` to `1`.  
- **Boundary Check**: Ensure no neighbor interactions are applied (no down neighbor for B in this case).  
- **Final State**: Update the board state by replacing the clicked cell's value while keeping others unchanged.  

## Cautions  
- **Original State**: Always use the board state **before** the click for calculations.  
- **No Chained Effects**: Only the clicked cell is modified; no additional interactions occur.  
- **Boundary Clipping**: If neighbors are out of bounds (e.g., B in row 1, column 2 has no down neighbor), ignore them.  

Current observations and environment feedback always override this skill.