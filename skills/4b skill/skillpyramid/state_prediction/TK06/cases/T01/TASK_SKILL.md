# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the left and right tanks in the valve's assigned pair to determine the comparison case (LOW, EQUAL, or HIGH).
3. Retrieve the delta vector for the valve and comparison case from the provided rules.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-delta-rule-inference**: Maps comparisons to deltas for valves V1, V2, and V3.
- **state-prediction-tk06-h01**: Provides the delta vector for V2 in the HIGH comparison case as [0, 0, +1, 0].

## Execution Checklist
1. **Identify the valve**: Confirm the specified valve is V2 (assigned to tanks B and C).
2. **Determine comparison_case**: Compare B (7) and C (6) in the before state. Since B > C, the comparison case is HIGH.
3. **Retrieve delta vector**: Use the rule for V2 in the HIGH case: [0, 0, +1, 0].
4. **Apply delta vector**: 
   - A: max(0, 8 + 0) = 8
   - B: max(0, 7 + 0) = 7
   - C: max(0, 6 + 1) = 7
   - D: max(0, 7 + 0) = 7
5. **Clamp negative values**: All values are non-negative, so no changes are needed.

## Cautions
- Delta vectors may vary across cases; always verify against provided rules.
- Initial observation must be used to determine comparison_case.
- If the comparison case is not explicitly defined (e.g., EQUAL), use the default rule for that valve.
- Ensure the delta vector applies to all four tanks simultaneously, even if the valve is only assigned to two tanks.