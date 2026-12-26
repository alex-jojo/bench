# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Physics simulation to predict water levels after opening a valve based on comparison cases and pre-defined delta vectors.

## Possible Strategies
1. Identify the valve and its assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison case (HIGH, LOW, EQUAL) based on the before state.
3. Retrieve the pre-defined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **state-prediction-tk08-h15**: Confirmed V3's LOW case delta as `[-1, 0, -1, +1]` (C < D). No data for HIGH (C > D) or EQUAL (C = D).
- **state-prediction-tk08-h03**: Observed V3's EQUAL case delta as `[1, 0, 0, 0]` (C = D) and LOW case `[-1, 0, -1, +1]` (C < D).
- **state-prediction-tk08-h09**: Observed V3's LOW case delta as `[-1, 0, -1, +1]` (C < D) with A and C decreasing, D increasing.
- **state-prediction-tk08-h20**: Confirmed V3's LOW case delta as `[-1, 0, -1, +1]` (C < D).

## Execution Checklist
1. **Identify Valve**: Confirm the valve action (V3 in this case).
2. **Determine Comparison Case**:
   - For V3, compare C (7) and D (4). Since 7 > 4, the comparison is HIGH.
3. **Retrieve Delta Vector**:
   - No explicit rule exists for V3's HIGH case in the retrieved skills.
   - **Assumption**: If LOW case for V3 is `[-1, 0, -1, +1]`, the HIGH case may be the inverse `[+1, 0, +1, -1]` (speculative).
4. **Apply Delta Vector**:
   - Before state: [9, 3, 7, 4].
   - After applying `[+1, 0, +1, -1]`:
     - A: 9 + 1 = 10
     - B: 3 + 0 = 3
     - C: 7 + 1 = 8
     - D: 4 - 1 = 3
5. **Clamp Values**: All values are non-negative, so no clamping needed.

## Cautions
- The delta vector for V3's HIGH case is **unverified** in the retrieved skills. This prediction assumes symmetry between HIGH and LOW cases, which may not hold.
- If the actual rule table differs, the result may be incorrect. Unobserved cases require explicit rule definitions.
- Always verify against a provided rule table if available.

Current observations and environment feedback always override this skill.