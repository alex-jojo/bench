# Predict G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on cell F (row 2, column 3) with an initial value of 0, applying glyph-specific neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its value (0).  
2. Apply g2 transition rules: flip the clicked cell and set the left neighbor to 1.  
3. Update the board state using the original values for simultaneous changes.  

## Retrieved Lessons
- **cell-flip-base**: Core toggling of the clicked cell (0→1).  
- **state-prediction-p09-h04**: Glyph-specific rules for g2: flip cell and set left neighbor to 1 when value is 0.  
- **state-prediction-p09-h03**: Apply glyph-based neighbor modifications (left neighbor for g2 when value is 0).  

## Execution Checklist
1. **Identify the clicked cell**: Confirm cell F (row 2, column 3) has glyph g2 and value 0.  
2. **Apply g2 rules**:  
   - Flip cell F from 0→1.  
   - Set left neighbor (E, row 2, column 2) from 0→1.  
3. **Update board state**:  
   - Use original values (before click) for all calculations.  
   - Simultaneously update the clicked cell and left neighbor.  
4. **Verify boundaries**: Ensure no out-of-bounds neighbors are modified.  

## Cautions
- **Stencil boundaries**: Only modify valid neighbors (left for g2 when value is 0).  
- **No chained clicks**: Do not trigger additional updates beyond the specified rules.  
- **Original state**: Always use the board state before the click for calculations.  

Current observations and environment feedback always override this skill.