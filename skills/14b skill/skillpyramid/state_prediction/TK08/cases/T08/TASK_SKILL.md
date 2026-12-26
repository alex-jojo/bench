# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the specified valve and its assigned tanks.
2. Compare the levels of the assigned tanks to determine the comparison case (HIGH, LOW, EQUAL).
3. Retrieve the corresponding delta vector for the valve and comparison case.
4. Apply the delta vector to the original levels, clamping negative values to zero.

## Retrieved Lessons
- **state-prediction-tk08-h09** confirms that for **V2** in the **LOW** case (B < C), the delta vector is `[0, -1, 0, 0]`.
- **state-prediction-tk08-h20** provides a consistent pattern for applying delta vectors simultaneously across all tanks.
- **state-prediction-tk08-h15** emphasizes that changes must be applied to all tanks at once, with negative levels clamped to zero.

## Execution Checklist
1. **Identify Valve**: Confirm the valve (V2) and its assigned tanks (B and C).
2. **Determine Comparison Case**: Check if B < C (LOW). Given starting levels [9, 7, 8, 8], B=7 and C=8 → LOW.
3. **Retrieve Delta Vector**: Use `[0, -1, 0, 0]` for V2 in the LOW case.
4. **Apply Delta Vector**: Update all tanks simultaneously:
   - A: 9 + 0 = 9
   - B: 7 - 1 = 6
   - C: 8 + 0 = 8
   - D: 8 + 0 = 8
5. **Clamp Negatives**: No values fall below zero.

## Cautions
- Ensure the correct delta vector is selected based on the valve and comparison case.
- Always apply changes to all tanks simultaneously.
- Negative levels must be clamped to zero, even if not explicitly stated in the delta vector.
- This skill assumes the provided delta vectors are accurate and consistent with the environment's rules.

Current observations and environment feedback always override this skill.