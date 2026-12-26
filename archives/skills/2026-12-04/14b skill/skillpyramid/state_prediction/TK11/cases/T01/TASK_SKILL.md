# Valve Action Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening valve V2, given the initial levels and the comparison state between B and C.

## Possible Strategies
1. Identify the comparison state between B and C (HIGH, EQUAL, LOW)
2. Apply the predefined delta pattern for V2 based on this state
3. Clamp any negative values to zero

## Retrieved Lessons
- From "valve-action-rules-based-on-tank-comparisons": V2 affects B-C pair, with changes dependent on comparison state.
- From "state-prediction-tk11-h02": When V2 is opened and B < C (LOW), B decreases by 1 and D increases by 1.
- From "state-prediction-tk11-h08": Changes are applied simultaneously to all tanks, with no changes to A or C in V2's LOW case.

## Execution Checklist
1. Confirm the initial levels [A, B, C, D] = [3, 3, 6, 3]
2. Verify the comparison state is LOW (B < C)
3. Apply the V2 adjustment for LOW state:
   - B = B - 1 → 3 - 1 = 2
   - D = D + 1 → 3 + 1 = 4
   - A and C remain unchanged
4. Clamp any negative values to zero (not needed here)
5. Final levels: [3, 2, 6, 4]

## Cautions
- Assumes the adjustment rules from H02 apply to this scenario.
- Does not account for untested V2 scenarios (EQUAL or HIGH states).
- If environment uses different rules for V2, prediction will fail.

Current observations and environment feedback always override this skill.