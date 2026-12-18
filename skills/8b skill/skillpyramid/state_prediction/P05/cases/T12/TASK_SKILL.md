# Board State Prediction for g2 Click (Value 1)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g2 glyph cell with value 1, applying glyph-specific transition rules to determine state changes.  

## Possible Strategies  
1. Confirm the clicked cell's glyph (g2) and value (1) from the observation.  
2. Apply the g2 transition rule: flip the clicked cell only (no neighbor interactions).  
3. Compute the new board state by updating the clicked cell while keeping others unchanged.  

## Retrieved Lessons  
- **board-transition-rules-g1-g2-g3**: For g2, clicking a cell with value 1 flips it to 0 without affecting neighbors.  

## Execution Checklist  
- **Verify Glyph**: Confirm the clicked cell (C) has glyph g2.  
- **Check Value**: Ensure the clicked cell's value is 1.  
- **Apply Rule**: Flip the clicked cell (C) from 1 to 0.  
- **Boundary Handling**: No neighbors are affected for g2.  
- **Simultaneous Update**: Use the original board state (111000100) to calculate changes.  

## Cautions  
- Ensure no chained clicks or boundary-related neighbor interactions occur.  
- Rules apply only to the clicked cell and its defined neighbors (none for g2).  
- The new board state must reflect only the flipped cell (C).  

Current observations and environment feedback always override this skill.