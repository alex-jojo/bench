# Valve Action Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks A, B, C, D after opening valve V3, given initial levels and a comparison state (LOW).

## Possible Strategies
1. Identify valve V3's assigned tanks (C and D).
2. Confirm the comparison state is LOW (C < D).
3. Apply the predefined delta for V3-LOW from observed rules: A+1, B+1, C-1, D+0.
4. Clamp any negative values to zero.

## Retrieved Lessons
- From **state-prediction-tk12-h10**: When V3 is opened and C < D (LOW), A and B increase by 1, C decreases by 1, D remains unchanged.
- From **valve-action-rules-based-on-tank-comparison-states**: Valve actions are deterministic based on comparison states (HIGH/LOW/EQUAL) and assigned tank pairs.

## Execution Checklist
1. Validate the valve is V3 and the comparison state is LOW.
2. Confirm the initial levels: [A=2, B=1, C=3, D=4].
3. Apply the delta: 
   - A = 2 + 1 = 3
   - B = 1 + 1 = 2
   - C = 3 - 1 = 2
   - D = 4 + 0 = 4
4. Ensure no levels are below zero (all values are valid).

## Cautions
- This rule applies only when the comparison state is LOW for V3 (C < D). Other states (HIGH, EQUAL) have different rules not tested here.
- No evidence exists for alternative delta patterns in untested scenarios. Assume the observed rule is fixed for this case.

Current observations and environment feedback always override this skill.