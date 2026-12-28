# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 0 in a 3x3 grid, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g2) and value (0).  
2. Apply the transition rule for g2: flip up and down neighbors when the clicked cell is 0.  
3. Update the board state using the original values for neighbor calculations.  

## Retrieved Lessons
- **cell-value-flip**: Flip the clicked cell's value (0 ↔ 1).  
- **state-prediction-p03-h20**: Apply glyph-specific neighbor interactions for g2 (flip up/down neighbors when clicked is 0).  
- **state-prediction-p03-h03**: Use original board state for simultaneous updates.  

## Execution Checklist
1. **Confirm clicked cell**: Button F (row 2, column 3) has glyph g2 and value 0.  
2. **Flip clicked cell**: Change F from 0 → 1.  
3. **Update neighbors**:  
   - Up neighbor (E) was 1 → 0.  
   - Down neighbor (G) was 1 → 0.  
4. **Apply changes**: Use original board values (before click) for neighbor calculations.  
5. **Construct new state**: Combine updated cell and neighbor values.  

## Cautions
- Ensure stencil rules (up/down for g2) are applied correctly.  
- Clip at boundaries (no out-of-bounds neighbors).  
- Use original board values for neighbor updates.  
- No chained clicks or unintended modifications to non-affected cells.  

Current observations and environment feedback always override this skill.