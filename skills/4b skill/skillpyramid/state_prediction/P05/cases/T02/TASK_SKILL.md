# State Prediction for P05-H07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking glyph g1 on cell H (row 3, column 2) with original value 0, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell (H) and confirm its value (0).  
2. Retrieve glyph g1's transition rules: flip the clicked cell to 1 and flip the down neighbor (if exists).  
3. Apply rules to flip the clicked cell and update neighbors based on original values.  
4. Generate the new board state using the original board and rules.  

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific transitions for g1, g2, and g3.  
- **state-prediction-p05-h06**: Applies shared rules for consistency in state transitions.  

## Execution Checklist
- **Locate cell H**: Row 3, column 2. Original value: 0.  
- **Glyph g1 rules**:  
  - Clicked cell (H) is 0 → flip to 1.  
  - Down neighbor (row 4, column 2) does not exist → no change.  
- **Apply changes**:  
  - H becomes 1.  
  - No other neighbors affected.  
- **Update board**: Replace H's value in the original state.  

## Cautions
- Ensure neighbor boundaries are respected (no out-of-bounds neighbors).  
- Verify that only the clicked cell and valid neighbors are updated.  
- Do not chain clicks or modify cells beyond defined rules.  

Current observations and environment feedback always override this skill.