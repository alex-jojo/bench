# Predict Valve Effect on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, and D after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve (V1, V2, or V3) is being opened.
2. **Determine Comparison Case**: Compare the levels of the tanks connected to the valve (A-B for V1, B-C for V2, C-D for V3) to classify as HIGH, EQUAL, or LOW.
3. **Fetch Delta Vector**: Retrieve the fixed delta vector for the valve-comparison pair from predefined rules.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector, ensuring no tank level drops below zero.
5. **Return Result**: Output the updated levels in [A, B, C, D] order.

## Retrieved Lessons
- **Valve V3 (C-D) with LOW Comparison**: 
  - Delta vector is `[-1, 0, 0, +1]` (based on observed examples where opening V3 in LOW case decreases tank A by 1 and increases tank D by 1).
  - This rule aligns with the example where `[10,5,2,4]` becomes `[9,5,2,5]` after opening V3 in LOW case.

## Execution Checklist
- **Valve Identification**: Confirm the action is `V3`.
- **Comparison Case**: Verify the comparison between C (1) and D (5) is LOW (C < D).
- **Delta Vector**: Apply `[-1, 0, 0, +1]` to the before state `[4, 5, 1, 5]`.
- **Simultaneous Updates**: 
  - A: `4 + (-1) = 3`
  - B: `5 + 0 = 5`
  - C: `1 + 0 = 1`
  - D: `5 + 1 = 6`
- **Clamping**: Ensure all values are non-negative (already satisfied).

## Cautions
- **Rule Consistency**: Some retrieved skills conflict on delta vectors for V3 LOW. Prioritize rules with explicit examples (e.g., state-prediction-tk09-h10).
- **No Extrapolation**: Only use deltas defined for tested cases. Avoid applying rules for unobserved comparisons (e.g., V3 EQUAL or HIGH).
- **Environment Feedback**: Always validate results against the current observation and task constraints.

Current observations and environment feedback always override this skill.