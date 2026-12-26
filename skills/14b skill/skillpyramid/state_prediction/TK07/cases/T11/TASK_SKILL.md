# Valve Action Prediction Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting tank levels [A, B, C, D] after opening a specific valve (V1, V2, or V3), based on the initial water levels and the comparison case of the connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) to be opened.
2. Compare the connected tanks for the valve:
   - V1: Compare A and B (HIGH, EQUAL, LOW)
   - V2: Compare B and C (HIGH, EQUAL, LOW)
   - V3: Compare C and D (HIGH, EQUAL, LOW)
3. Retrieve the delta vector from lower-level skills for the specific valve-comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.

## Retrieved Lessons
- From **state-prediction-tk07-h02**: When V1 is opened and A < B (LOW), the delta vector is [0, -1, 0, 0] (B decreases by 1).
- From **valve-action-rules-based-on-tank-comparison**: Delta vectors are valve-specific and must be retrieved based on the comparison case (HIGH, EQUAL, LOW).

## Execution Checklist
1. **Identify the valve**: In this case, V1 is specified.
2. **Determine the comparison case**:
   - For V1, compare A (5) and B (8). Since 5 < 8, the comparison case is **LOW**.
3. **Retrieve the delta vector**:
   - From **state-prediction-tk07-h02**, the delta for V1 with LOW is [0, -1, 0, 0].
4. **Apply the delta vector**:
   - A: 5 + 0 = 5
   - B: 8 + (-1) = 7
   - C: 9 + 0 = 9
   - D: 2 + 0 = 2
5. **Clamp negative values**: All values are non-negative, so no changes needed.

## Cautions
- This skill assumes the existence of a rule table mapping valves and comparison cases to delta vectors. If no rule is available for a specific case, the prediction may be inaccurate.
- Only the specified valve is opened; other valves remain inactive.
- Negative tank levels are clamped to zero after applying changes.

Current observations and environment feedback always override this skill.