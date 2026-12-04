# Valve Action Prediction for V3 (EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening valve V3 when the comparison between tanks C and D is EQUAL (C == D).

## Possible Strategies
1. Identify V3's assigned tanks (C and D)
2. Confirm the EQUAL comparison state (C == D)
3. Apply the predefined change pattern for V3+EQUAL:
   - B decreases by 1
   - C increases by 1
   - D decreases by 1
   - A remains unchanged
4. Clamp any negative values to 0

## Retrieved Lessons
- From "valve-action-rules-based-on-tank-comparisons": V3 affects tanks C and D, with changes dependent on their comparison state.
- From "state-prediction-tk11-h08": When V3 is opened and C == D, B-1, C+1, D-1.
- From "state-prediction-tk11-h13": Confirmed EQUAL case for V3 results in B-1, C+1, D-1.
- From "state-prediction-tk11-h02": EQUAL case for V3 shows B-1, C+1, D-1.

## Execution Checklist
1. Validate initial state: [A=9, B=6, C=6, D=6] with action V3
2. Confirm comparison state: C (6) == D (6) → EQUAL
3. Apply changes:
   - A remains 9
   - B = 6 - 1 = 5
   - C = 6 + 1 = 7
   - D = 6 - 1 = 5
4. Clamp values: All results (9, 5, 7, 5) are non-negative

## Cautions
- This skill assumes the EQUAL case for V3 follows the observed pattern (B-1, C+1, D-1)
- No evidence exists for alternative patterns in this specific scenario
- If initial state interpretation differs (e.g., different comparison), results would change
- Does not account for potential external interference or untested scenarios

Current observations and environment feedback always override this skill.