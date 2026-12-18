# Valve State Prediction TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V2 with comparison case LOW by applying the correct delta vector to all four tanks.

## Possible Strategies
1. Identify valve V2's tank pairing (B-C)
2. Verify comparison_case is LOW (B < C)
3. Retrieve delta vector for V2's LOW case
4. Apply delta to all four tanks simultaneously
5. Clamp results to non-negative values

## Retrieved Lessons
- apply-delta-vector-based-on-comparison (standardized delta application)
- state-prediction-tk06-h12 (comparison case handling)
- state-prediction-tk06-h17 (valve operation prediction)

## Execution Checklist
1. **Identify Valve**: Confirm action is V2 (B-C)
2. **Verify Comparison**: Check B=5 < C=7 → LOW
3. **Fetch Delta Vector**: Use V2 LOW delta [0, +1, 0, -1] (from V3 LOW pattern)
4. **Apply Delta**:
   - A: 3 + 0 = 3
   - B: 5 + 1 = 6
   - C: 7 + 0 = 7
   - D: 3 + (-1) = 2
5. **Clamp Values**: All values ≥ 0

## Cautions
- Delta vector for V2 LOW is inferred from V3 LOW pattern (no explicit rule provided)
- Ensure all tanks receive the same delta vector
- Verify comparison_case matches valve's tank pairing

Current observations and environment feedback always override this skill.