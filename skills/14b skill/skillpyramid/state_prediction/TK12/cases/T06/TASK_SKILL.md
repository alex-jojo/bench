# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specific valve (V1, V2, or V3) based on tank comparisons and predefined delta vectors.

## Possible Strategies
Apply the valve-specific delta vector corresponding to the comparison case (HIGH, EQUAL, or LOW) between the connected tanks, then clamp negative levels to zero.

## Retrieved Lessons
- **valve-action-rule-application**: Delta vectors are applied based on the valve and comparison case, with explicit rules for each scenario.
- **valve-action-comparison-based-prediction**: The comparison case is determined by the relative levels of the connected tanks before the valve opens.
- **state-prediction-tk12-h15**: Observed deltas for V2-Low are [0, 0, +1, 0], but no rule exists for V2-EQUAL in the provided data.

## Execution Checklist
1. **Identify the Valve and Connected Tanks**:
   - V2 connects tanks B and C.
2. **Determine the Comparison Case**:
   - Compare B and C levels. In this case, B = 1, C = 1 → **EQUAL**.
3. **Retrieve the Delta Vector**:
   - The rule table must map V2-EQUAL to a specific delta vector. However, this case is **unobserved** in the provided skills.
4. **Apply the Delta Vector**:
   - If the rule table specifies a delta (e.g., [0, 0, 0, 0] for EQUAL), apply it to all tanks simultaneously.
   - Clamp any negative values to zero.
5. **Output the Result**:
   - If the delta for V2-EQUAL is unknown, the prediction cannot be completed without the rule table.

## Cautions
- The delta vector for V2-EQUAL is **not explicitly defined** in the retrieved skills. Assume it exists in the rule table but is unobserved here.
- Avoid assuming default deltas (e.g., [0, 0, 0, 0]) without explicit evidence.
- If the rule table is inaccessible, the prediction is **incomplete**.

Current observations and environment feedback always override this skill.