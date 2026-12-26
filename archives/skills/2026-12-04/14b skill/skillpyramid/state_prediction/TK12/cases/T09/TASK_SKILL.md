# Valve Action Prediction for V2 (B-C Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening valve V2 when the comparison state between B and C is HIGH (B > C).

## Possible Strategies
1. Identify V2's assigned tanks (B and C)
2. Confirm the comparison state is HIGH (B > C)
3. Apply the predefined change pattern for V2-HIGH from observed trajectories
4. Calculate new levels with simultaneous updates
5. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk12-h10: When V2 is opened and B > C (HIGH), A increases by 1, B decreases by 1, C remains unchanged, D decreases by 1.
- From state-prediction-tk12-h07: Confirmed V2-HIGH pattern matches with A+1, B-1, D-1.
- From state-prediction-tk12-h14: Additional validation of V2's behavior when B > C.

## Execution Checklist
1. Verify the action is V2 and comparison state is HIGH
2. Confirm initial levels: A=8, B=9, C=3, D=4
3. Apply changes:
   - A = 8 + 1 = 9
   - B = 9 - 1 = 8
   - C = 3 (unchanged)
   - D = 4 - 1 = 3
4. Ensure all values ≥ 0 (they are)
5. Return final levels [9, 8, 3, 3]

## Cautions
- This rule applies only when B > C (HIGH) for V2
- No evidence for alternative patterns in this specific scenario
- Unpredictable behavior for untested comparison states (EQUAL, LOW)
- Assume fixed change patterns as per observed trajectories

Current observations and environment feedback always override this skill.