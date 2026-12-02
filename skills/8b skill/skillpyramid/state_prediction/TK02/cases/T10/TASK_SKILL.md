# Valve Action Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks. The adjustment rules depend on whether the comparison is HIGH, EQUAL, or LOW.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the levels of the connected tanks before opening the valve.
3. Apply the fixed adjustment rules for the specified comparison (HIGH, EQUAL, or LOW).
4. Simultaneously update all tanks and clamp any negative values to zero.

## Retrieved Lessons
- **Valve-Driven Tank Adjustment via Comparative Analysis** (valve-comparison-adjustment-pattern): 
  - For **HIGH** comparison, the left tank is adjusted down by 1, and the right tank remains unchanged. 
  - For **EQUAL**, the left tank is adjusted up by 1. 
  - For **LOW**, the left tank is adjusted up by 1. 
- **Valve Effects Based on Tank Comparison** (state-prediction-tk02-h19): 
  - Opening V1 increases the left tank (A) by 1 regardless of comparison. 
  - This rule conflicts with the general pattern but is supported by specific examples. 
- **Valve Action Rules Based on Comparison** (state-prediction-tk02-h08): 
  - For V1 (A/B), **HIGH** (A > B) means increase B by 1. 
  - This contradicts other rules but is observed in specific cases. 

## Execution Checklist
1. **Identify connected tanks**: V1 connects A and B. 
2. **Compare levels**: A=5, B=2 → A > B (HIGH). 
3. **Apply adjustment rules**: 
   - For HIGH comparison, adjust left tank (A) down by 1. 
   - Resulting levels: A=4, B=2. 
   - Tanks C and D remain unchanged (7 and 9). 
4. **Clamp values**: All values are non-negative, so no changes needed. 

## Cautions
- The adjustment rules may vary between retrieved skills. Prioritize the general pattern from "valve-comparison-adjustment-pattern" unless specific examples override it. 
- Ensure all tank levels are non-negative after adjustments. 
- The comparison outcome must align with the valve's fixed adjustment rules. 

Current observations and environment feedback always override this skill.