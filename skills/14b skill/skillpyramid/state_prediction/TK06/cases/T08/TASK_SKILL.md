# Valve Action State Prediction for V2 LOW

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening valve V2 when the comparison state between B and C is LOW (B < C).

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Confirm comparison state is LOW (B < C)
3. Apply the observed change pattern: 
   - A increases by 1
   - B remains unchanged
   - C decreases by 1
   - D decreases by 1
4. Clamp any negative levels to zero

## Retrieved Lessons
- From **state-prediction-tk06-h08**: When V2 is LOW (B < C), A increases by 1, B unchanged, C decreases by 1, D decreases by 1 (confirmed in step 1 of trajectory H08).
- From **state-prediction-tk06-h05**: Similar pattern observed for V2 LOW (A+1, C-1, D-1).
- From **valve-driven-state-prediction-pattern**: General framework for applying valve-specific changes based on comparison states.

## Execution Checklist
1. Verify the valve action is V2 and the comparison state is LOW (B < C)
2. Apply the following deltas:
   - A = A_before + 1
   - B = B_before
   - C = C_before - 1
   - D = D_before - 1
3. Ensure no tank level goes below zero:
   - If D_before - 1 < 0, set D to 0
4. Return the final levels [A, B, C, D]

## Cautions
- The observed pattern for V2 LOW comes from limited trajectory data (H08 step 1). While consistent with other skills, untested scenarios may exist.
- If D_before is 0, the D adjustment would result in 0 (no negative clamping needed).
- This skill assumes the valve's change pattern is fixed for the given comparison state, as specified in the task description.

Current observations and environment feedback always override this skill.