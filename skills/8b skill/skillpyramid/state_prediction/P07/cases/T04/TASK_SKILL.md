# Predict Board State After g2 Click (Value 1)  

## Purpose  
Predicts the board state after clicking a g2 cell with pre-click value 1, applying glyph-specific transition rules using the original board state.  

## Possible Strategies  
1. Confirm the clicked cell (H) has pre-click value 1.  
2. Toggle the cell's state (0 ↔ 1) using `toggle-cell-state`.  
3. Apply g2-specific neighbor rules: toggle the cell to the right (I) and down (out of bounds, so only I is toggled).  
4. Apply all changes simultaneously using the original board state.  

## Retrieved Lessons  
- **toggle-cell-state**: Inverts the clicked cell's state (0 ↔ 1) without affecting neighbors.  
- **state-prediction-p07-h06**: For g2 cells with value 1, toggle self, right, and down neighbors (with boundary clipping).  

## Execution Checklist  
1. **Verify Pre-Click Value**: Confirm cell H is 1 (original state: `000100111` → H=1).  
2. **Toggle Self**: Apply `toggle-cell-state` to H, changing it to 0.  
3. **Toggle Right Neighbor**: Cell I (original value 1) is toggled to 0.  
4. **Ignore Down Neighbor**: H is at the bottom row (row 3), so no down neighbor exists.  
5. **Simultaneous Update**: Apply all changes based on the original board state (`000100111`).  
6. **Final State**: New state is `000100100` (H=0, I=0; others unchanged).  

## Cautions  
- Ensure all changes use the **original board state** (before the click).  
- Boundary clipping: Down neighbor for H is ignored.  
- No chained clicks or partial updates; all changes are applied simultaneously.  

Current observations and environment feedback always override this skill.