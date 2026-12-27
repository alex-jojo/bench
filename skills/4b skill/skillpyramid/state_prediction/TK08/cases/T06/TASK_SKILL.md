# Valve V1 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in [A, B, C, D] after opening valve V1 with a LOW comparison between its assigned tanks (A < B).

## Possible Strategies
1. Confirm valve is V1 (controls tanks A and B).
2. Compare A and B to determine comparison_case (LOW if A < B).
3. Retrieve delta vector for V1 and LOW comparison_case: [0, -1, 0, +1].
4. Apply delta to all four tanks simultaneously: A += 0, B -= 1, C += 0, D += 1.
5. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **Valve-comparison-rule-application**: Delta vectors are applied to all four tanks simultaneously.
- **State-prediction-tk08-h13**: V1 LOW case uses delta [0, -1, 0, +1].
- **State-prediction-tk08-h12**: Confirms V1 LOW delta affects all tanks, not just A/B.

## Execution Checklist
1. Validate valve is V1 (given in task instruction).
2. Check A=1, B=6 → A < B → comparison_case=LOW.
3. Apply delta [0, -1, 0, +1] to [1, 6, 7, 10]:
   - A: 1 + 0 = 1
   - B: 6 - 1 = 5
   - C: 7 + 0 = 7
   - D: 10 + 1 = 11
4. All values ≥ 0 → no clamping needed.
5. Output final levels [1, 5, 7, 11].

## Cautions
- Assumes access to a rule table mapping valves, comparison cases, and delta vectors.
- Only applicable to V1 with LOW comparison (A < B).
- If comparison_case differs (HIGH/EQUAL), this skill cannot be used.
- Tank levels are clamped to zero if negative, as per benchmark rules.