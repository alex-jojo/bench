# Button Click Transition Rules for Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 cell with value 0, applying transition rules for cell toggling and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (0).  
2. Apply base-cell-flip to toggle the clicked cell (0 → 1).  
3. Apply g2-specific neighbor rules: if the clicked cell is 0, flip the right neighbor (if it exists).  
4. Update the board state using original values and stencil-defined patterns.  

## Retrieved Lessons
- **base-cell-flip**: Toggles clicked cell (0 ↔ 1) without neighbor changes.  
- **state-prediction-p07-h05**: For g2, if cell is 0, flip right neighbor (if it is 1).  
- **state-prediction-p07-h13**: Confirms no neighbor changes for g2 unless specific rules apply.  

## Execution Checklist
1. **Confirm glyph**: Button H (row 3, column 2) has glyph g2.  
2. **Verify value**: Clicked cell H is 0.  
3. **Toggle clicked cell**: Flip H from 0 → 1.  
4. **Check right neighbor**: I (column 3) is 1 → flip to 0.  
5. **Apply changes**: Update board state using original values (before click).  
6. **Clip boundaries**: Ensure no out-of-bounds neighbors are modified.  

## Cautions
- Rules depend on both glyph (g2) and clicked cell value (0).  
- Neighbor effects are glyph-specific and depend on original states.  
- Boundary checks: Clip at edges, but neighbors are unaffected by base-cell-flip.  
- The initial board state is "000011101" (A-I).  

Current observations and environment feedback always override this skill.