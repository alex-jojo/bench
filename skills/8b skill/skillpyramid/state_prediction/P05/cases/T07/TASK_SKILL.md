# Board State Prediction for g1 Click  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g1 glyph cell using glyph-specific transition rules, original board state, and neighbor interactions.  

## Possible Strategies  
1. Confirm the clicked cell's glyph (g1) and original value (1).  
2. Apply g1's rule: flip the cell and its down neighbor (if within bounds).  
3. Use the original board state to compute changes without chaining effects.  

## Retrieved Lessons  
- **board-transition-rules-g1-g2-g3**: g1 with value 1 flips the cell and its down neighbor. Boundary conditions (e.g., bottom row) prevent neighbor interactions.  

## Execution Checklist  
- **Verify Glyph**: Confirm the clicked cell (F) has glyph g1.  
- **Check Value**: Confirm the original value of F is 1.  
- **Identify Affected Cells**:  
  - **Clicked Cell (F)**: Flip from 1 → 0.  
  - **Down Neighbor (I)**: Flip from 1 → 0 (valid as it is within bounds).  
- **Preserve Other Cells**: All other cells (A, B, C, D, E, G, H) remain unchanged.  
- **Compute New State**: Combine flipped values with unchanged cells.  

## Cautions  
- Ensure all updates use the original board state (before the click).  
- Handle boundary conditions: if the down neighbor is out of bounds (e.g., bottom row), only flip the clicked cell.  
- No intermediate rewards or chained clicks are considered.  

Current observations and environment feedback always override this skill.