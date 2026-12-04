# Valve Action Prediction for TK05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, D after opening a specific valve based on pre-defined rules for each valve-comparison state combination.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine if the left is HIGH, EQUAL, or LOW relative to the right
3. Apply the pre-defined level changes for the valve-comparison combination
4. Clamp any negative values to zero

## Retrieved Lessons
- **valve-action-comparison-based**: Valve actions follow fixed patterns based on tank comparisons (HIGH, EQUAL, LOW). For V1 HIGH, multiple rules exist but A-1, B+1 is most commonly cited.
- **state-prediction-tk05-h06**: Confirms V1 HIGH may involve A-1, B+1 (observed in H06 step 2).
- **state-prediction-tk05-h09**: Shows V1 HIGH can cause A-1, B+1, D+1 (observed in H09 step 3).

## Execution Checklist
1. **Identify valve and comparison state**:
   - Valve: V1 (A-B)
   - Comparison: HIGH (A > B)
2. **Apply valve-specific changes**:
   - Based on retrieved skills, V1 HIGH typically results in:
     - A-1
     - B+1
     - (Some trajectories also show D+1, but this is not consistently documented)
3. **Clamp negative values to zero**:
   - No negative values expected in this case
4. **Final levels**:
   - A: 5 - 1 = 4
   - B: 2 + 1 = 3
   - C: 3 (unchanged)
   - D: 6 (unchanged)

## Cautions
- Valve change patterns are trajectory-dependent and may vary. The most consistent rule for V1 HIGH is A-1, B+1.
- Some trajectories suggest additional changes (e.g., D+1), but these are not universally documented.
- Always clamp negative values to zero explicitly.

Current observations and environment feedback always override this skill.