# Button Click Transition Prediction for g3 Glyph (Value 0)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the board state after clicking a g3 cell with value 0, applying glyph-specific transition rules while respecting original board state and boundary constraints.  

## Possible Strategies  
1. Verify clicked cell (A) is g3 and has value 0  
2. Apply base toggle operation to clicked cell  
3. Determine neighbor modification pattern based on g3 glyph and original 0 value  
4. Compute new board state with all changes applied simultaneously  

## Retrieved Lessons  
- **toggle-cell-value**: Base operation for inverting clicked cell's value (0 ↔ 1)  
- **state-prediction-p08-h15**: Glyph-specific rules for g3 require neighbor toggling only if original value was 1  
- **state-prediction-p08-h08**: g3 glyphs always trigger value toggle, but neighbor interactions depend on pre-click value  

## Execution Checklist  
1. **Verify Cell Identity**:  
   - Confirm clicked cell is A (row 1, column 1) with glyph g3  
   - Confirm pre-click value is 0 (from "011010001" board state)  

2. **Apply Core Toggle**:  
   - Invert clicked cell's value: 0 → 1  
   - Leave all other cells unchanged  

3. **Check Neighbor Rules**:  
   - Since original value was 0 (not 1), **no neighbor toggling** occurs  
   - Clip at boundaries (no action for out-of-bounds cells)  

4. **Simultaneous Update**:  
   - Apply changes using original board state ("011010001")  
   - Final state: A=1, others unchanged → "111010001"  

## Cautions  
- Same glyph (g3) may behave differently based on pre-click value (0 vs 1)  
- Changes must use original board state, not intermediate values  
- Neighbor modification patterns are glyph-specific and value-dependent  
- No chained clicks or boundary-wraparound effects  

Current observations and environment feedback always override this skill.