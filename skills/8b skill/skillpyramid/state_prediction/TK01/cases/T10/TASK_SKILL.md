# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks to determine the comparison_case (HIGH/EQUAL/LOW)
3. Retrieve the delta vector for the valve and comparison_case from the rule table
4. Apply the delta vector to all four tanks simultaneously with zero-clamping

## Retrieved Lessons
- **Valve V1 (A and B):** 
  - **LOW (A < B):** Delta vector `[-1, +1, 0, 0]` (from state-prediction-tk01-h12)
- **Clamping Rule:** All tank levels must be non-negative after applying deltas (from valve-delta-rule-application)
- **Delta Application:** Changes are applied simultaneously to all four tanks (from valve-delta-rule-application)

## Execution Checklist
1. **Identify Valve:** Confirm action is V1
2. **Determine Comparison Case:** 
   - For V1 (A-B): Compare A (0) and B (1). Since 0 < 1, comparison_case is LOW
3. **Retrieve Delta Vector:** 
   - For V1 LOW: Use delta `[-1, +1, 0, 0]` (from state-prediction-tk01-h12)
4. **Apply Delta Vector:**
   - A: max(0, 0 + (-1)) = 0
   - B: max(0, 1 + 1) = 2
   - C: max(0, 5 + 0) = 5
   - D: max(0, 8 + 0) = 8
5. **Output Result:** [0, 2, 5, 8]

## Cautions
- Ensure delta vectors are applied to all four tanks simultaneously
- Verify comparison_case calculation before applying deltas
- Clamp all results to zero if negative
- Use only the delta vector explicitly defined for the valve and comparison_case
Current observations and environment feedback always override this skill.