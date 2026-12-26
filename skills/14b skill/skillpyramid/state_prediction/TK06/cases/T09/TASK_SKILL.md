# Valve Action Prediction for V3-High Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening valve V3 when the comparison between its assigned tanks (C and D) is HIGH (C > D).

## Possible Strategies
Apply the valve-specific delta vector for V3-HIGH case using the observed pattern from historical data. The delta vector is [0, +1, -1, +1], which increases B by 1, decreases C by 1, and increases D by 1 while leaving A unchanged.

## Retrieved Lessons
- From **state-prediction-tk06-h05**: V3-HIGH applies delta [0, +1, -1, +1] (observed in H05 step 2: C > D → B↑1, C↓1, D↑1).
- From **state-prediction-tk06-h15**: V3-HIGH applies delta [0, +1, -1, +1] (observed in H15-step1: C > D → B↑1, C↓1, D↑1).
- From **valve-action-rules-based-on-tank-comparison-cases**: Delta vectors are valve-specific and must be applied to all four tanks simultaneously.

## Execution Checklist
1. Confirm valve assignment: V3 connects tanks C and D.
2. Validate comparison case: C (7) > D (5) → HIGH.
3. Retrieve delta vector for V3-HIGH: [0, +1, -1, +1].
4. Apply delta to all tanks:
   - A: 1 + 0 = 1
   - B: 5 + 1 = 6
   - C: 7 - 1 = 6
   - D: 5 + 1 = 6
5. Clamp all values to ≥0 (no clipping needed here).

## Cautions
- Ensure the delta vector is correctly mapped to V3-HIGH case.
- Verify that the initial levels [1, 5, 7, 5] match the HIGH comparison (C > D).
- If the rule table is missing or inconsistent, use the most frequently observed delta pattern.

Current observations and environment feedback always override this skill.