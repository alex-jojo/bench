# Valve Effect Prediction for V2 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 when the comparison between tanks B and C is EQUAL, based on predefined valve effects.

## Possible Strategies
1. **Identify Valve and Tanks**: V2 affects tanks B and C.  
2. **Evaluate Comparison**: Determine if B and C are EQUAL.  
3. **Apply Predefined Effect**: For EQUAL, increment C by 1 and leave B unchanged.  
4. **Clamp Values**: Ensure all levels remain non-negative.  

## Retrieved Lessons
- **Valve Effects Based on Comparison** (state-prediction-tk05-h07): For V2, EQUAL comparison triggers C +1.  
- **Valve Behavior Inference from Trajectory** (state-prediction-tk05-h17): V2 increases C by 1 when B and C are EQUAL.  
- **Valve Effects Based on Tank Comparisons** (valve-effects-comparison-based): Changes are applied simultaneously and clamped to zero if necessary.  

## Execution Checklist
1. **Check Comparison**: Confirm B and C are EQUAL (5 and 5 in this case).  
2. **Apply Effect**:  
   - Tank B: No change (remains 5).  
   - Tank C: Increase by 1 (5 → 6).  
3. **Clamp Values**: All levels are non-negative, so no adjustments needed.  
4. **Output Result**: Final levels [9, 5, 6, 7].  

## Cautions
- Assumes fixed valve effects based on comparison (EQUAL for V2 triggers C +1).  
- No action commands are executed; this skill provides a predictive framework.  
- If the environment provides new data, update the rules accordingly.  
- Current observations and environment feedback always override this skill.