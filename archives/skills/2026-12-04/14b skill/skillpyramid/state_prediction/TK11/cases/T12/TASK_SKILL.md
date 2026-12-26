# Valve Action Prediction for TK11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels [A, B, C, D] after opening a single valve (V1, V2, or V3), based on the valve's assigned tank pair and their comparison state (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's assigned tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the state (HIGH, EQUAL, LOW)
3. Apply the valve-specific adjustment pattern for that state (from observed rules)
4. Clamp any negative levels to 0
5. Ensure all changes occur simultaneously

## Retrieved Lessons
- From "valve-action-rules-based-on-tank-comparisons": All valves apply -1, 0, or +1 changes to tanks simultaneously, with non-negative clamping.
- From "state-prediction-tk11-h08": For V3 (C-D) in HIGH state (C > D), B decreases by 1 and C decreases by 1.
- From "state-prediction-tk11-h13": Confirmed V3 HIGH (C > D) causes B-1 and C-1, with D unchanged.

## Execution Checklist
1. **Identify Valve Pair**: For V3, compare C (10) and D (7)
2. **Determine Comparison State**: C (10) > D (7) → HIGH
3. **Apply Adjustment**:
   - B = max(0, 0 - 1) = 0
   - C = 10 - 1 = 9
   - D remains 7
   - A remains 9
4. **Verify Non-Negative**: All levels ≥ 0

## Cautions
- Adjustment patterns are derived from observed examples and may not cover all edge cases.
- Do not assume changes to tanks outside the valve's assigned pair unless explicitly documented.
- Clamp all negative levels to 0, even if that results in no visible change (e.g., B=0 → B=0 after -1).

Current observations and environment feedback always override this skill.