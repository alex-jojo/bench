# Valve-Driven Tank Level Prediction for V2 with HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening valve V2 with a HIGH comparison case (B > C), applying fixed delta vectors derived from the valve's associated tanks.

## Possible Strategies
1. **Identify the valve**: Confirm the active valve is V2 (assigned to tanks B and C).
2. **Determine comparison_case**: Compare B and C levels. If B > C, the comparison_case is HIGH.
3. **Retrieve delta vector**: Use the delta vector for V2 and HIGH comparison_case (e.g., [0, 0, +1, 0] from trajectory data).
4. **Apply delta vector**: Update all four tanks simultaneously using the delta vector.
5. **Clamp negative values**: Ensure all tank levels remain non-negative.

## Retrieved Lessons
- **valve-driven-tank-level-prediction**: Uses delta vectors from comparison cases.
- **state-prediction-tk05-h18**: Confirms V2 HIGH (B > C) delta [0, 0, +1, 0].
- **state-prediction-tk05-h16**: Supports V2 HIGH delta [0, 0, +1, 0].
- **state-prediction-tk05-h02**: Inference from trajectory data for V2 LOW (B < C) delta [0, 0, +1, 0], though this is for a different comparison case.

## Execution Checklist
1. **Confirm valve**: The active valve is V2 (B and C).
2. **Compare B and C**: Check if B > C (HIGH). In this case, B=9, C=2 → HIGH.
3. **Fetch delta vector**: Use [0, 0, +1, 0] for V2 and HIGH comparison_case.
4. **Apply delta**:
   - A: 5 + 0 = 5
   - B: 9 + 0 = 9
   - C: 2 + 1 = 3
   - D: 9 + 0 = 9
5. **Clamp values**: All levels are non-negative, so no changes needed.

## Cautions
- Delta vectors depend on the rule table, which is inferred from trajectory data. Ensure the comparison_case is correctly calculated between the valve's assigned tanks.
- The delta vector [0, 0, +1, 0] is derived from trajectory evidence but may not generalize beyond the observed cases.
- If the comparison_case is not HIGH, use the appropriate delta vector from other retrieved skills (e.g., EQUAL or LOW for V2).
- Current observations and environment feedback always override this skill.