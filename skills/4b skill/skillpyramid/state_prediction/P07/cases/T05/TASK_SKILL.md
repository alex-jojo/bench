# Predict Board After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell, applying glyph-specific neighbor rules and cell flipping.

## Possible Strategies
1. Identify the clicked cell (A) and confirm its glyph (g2).  
2. Verify the clicked cell's original value (1).  
3. Apply g2 transition rules: toggle the clicked cell and check neighbor interactions.  
4. Use the original board state to compute new values based on neighbor_table.  

## Retrieved Lessons
- **base-cell-flip**: Toggles the clicked cell's value (0 ↔ 1).  
- **state-prediction-p07-h17**: For g2, if the clicked cell is 1, the right neighbor flips if it is 0.  
- **state-prediction-p07-h09**: Glyph-specific transitions apply universally.  

## Execution Checklist
1. **Locate the clicked cell**: A (row 1, column 1).  
2. **Confirm glyph**: g2.  
3. **Check clicked cell value**: 1 (original).  
4. **Toggle clicked cell**: A becomes 0.  
5. **Apply g2 neighbor rules**:  
   - Right neighbor (B) is 1. Since B is 1, no flip.  
6. **Apply changes simultaneously**: Use original board state for all updates.  
7. **Clip boundaries**: No out-of-bounds neighbors.  

## Cautions
- Ensure stencil boundaries are respected.  
- Verify neighbor_table application for (clicked=1) cases.  
- Avoid chained clicks.  

Current observations and environment feedback always override this skill.