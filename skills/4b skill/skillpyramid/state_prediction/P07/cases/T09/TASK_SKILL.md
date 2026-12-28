# Button Click Transition Rules for Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell B (row 1, column 2) with initial value 0.

## Possible Strategies
1. Identify the clicked cell's glyph (g3).  
2. Check its original value (0).  
3. Apply glyph-specific transition rules:  
   - For g3, if the cell is 0, toggle it to 1.  
   - No neighbor interactions (as per base-cell-flip and h13).  
4. Compute the new board state using original values.

## Retrieved Lessons
- **base-cell-flip**: Toggles clicked cell (0 ↔ 1) with no neighbor changes.  
- **state-prediction-p07-h13**: Confirms no neighbor interactions for g3.  
- **state-prediction-p07-h20**: Specifies g3 uses base-cell-flip, no neighbor effects when cell is 0.

## Execution Checklist
1. **Identify glyph**: Button B is glyph g3.  
2. **Check clicked cell value**: Original value is 0.  
3. **Apply transition rule**: Toggle cell B from 0 → 1.  
4. **Compute new board**:  
   - Original board: 0 0 0 0 1 0 0 1 0  
   - After click: 0 1 0 0 1 0 0 1 0  

## Cautions
- Ensure neighbor stencil boundaries are respected (no out-of-bounds changes).  
- Apply changes simultaneously using original board state.  
- No chained clicks or neighbor modifications for g3 when cell is 0.  

Current observations and environment feedback always override this skill.