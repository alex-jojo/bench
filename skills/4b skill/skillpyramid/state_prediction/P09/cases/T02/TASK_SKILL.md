# Predict G3 Click on 3x3 Grid

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell G (row 3, column 1) with an initial value of 0, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its original value (0).  
2. Apply the g3 transition rule: flip the clicked cell (0→1) with no neighbor modifications.  
3. Use the original board state to calculate simultaneous updates.  

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's value (0→1 or 1→0) with no neighbor modifications.  
- **state-prediction-p09-h03**: For glyph g3, no neighbor modifications are applied.  
- **state-prediction-p09-h04**: Applies glyph-specific rules (g3 has no neighbor effects).  

## Execution Checklist
1. **Confirm glyph**: The clicked cell (G) has glyph g3.  
2. **Check value**: The clicked cell (G) is 0.  
3. **Apply flip**: Toggle G from 0→1.  
4. **Update neighbors**: No neighbors are modified (g3 has no stencil effects).  
5. **Generate final state**: Use original board values to apply changes simultaneously.  

## Cautions
- Glyph g3 has no neighbor modifications.  
- Ensure the clicked cell is within bounds (G is valid).  
- Use the original board state for all updates.  

Current observations and environment feedback always override this skill.