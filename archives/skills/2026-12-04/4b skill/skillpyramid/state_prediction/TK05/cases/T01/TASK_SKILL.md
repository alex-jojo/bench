# Valve Effects Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, based on the comparison between tanks C and D before activation.

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: V3 is assigned to tanks C and D.  
2. **Compare Assigned Tanks**: Evaluate the comparison (LOW, EQUAL, or HIGH) between C and D.  
3. **Apply Predefined Effect**: Use the comparison result to trigger V3's effect (e.g., C+1, D+1 for LOW).  
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.  

## Retrieved Lessons
- **V3 (C-D) when LOW (C < D)**: C increases by 1, D increases by 1 (from `state-prediction-tk05-h07`).  
- **V3 (C-D) when HIGH (C > D)**: D decreases by 1 (from `state-prediction-tk05-h18`).  
- **Clamping Rules**: Negative values are set to zero (from the benchmark description).  

## Execution Checklist
1. **Identify Valve**: Confirm the valve is V3.  
2. **Compare Tanks C and D**:  
   - Current levels: C = 6, D = 7 → **LOW** (C < D).  
3. **Apply V3 Effect**:  
   - C increases by 1 → 6 → 7.  
   - D increases by 1 → 7 → 8.  
4. **Update All Tanks**:  
   - A and B remain unchanged (2, 0).  
   - Final levels: [2, 0, 7, 8].  
5. **Validate Clamping**: No negative values, so no changes needed.  

## Cautions
- **Unverified Cases**: Rules for EQUAL comparisons are untested and not applicable here.  
- **Data Consistency**: The provided trajectory may have inconsistencies (e.g., step 6 in `state-prediction-tk05-h18`).  
- **Action Space**: No executable commands are generated, as the task requires prediction, not interaction.  

Current observations and environment feedback always override this skill.