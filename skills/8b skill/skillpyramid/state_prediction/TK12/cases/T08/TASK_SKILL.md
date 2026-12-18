# Predict Valve Impact on Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the initial levels and a comparison case (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve (V1, V2, or V3) is specified.
2. **Determine Comparison Case**: Compare the relevant tanks (A-B for V1, B-C for V2, C-D for V3) to classify as HIGH, EQUAL, or LOW.
3. **Retrieve Delta Vector**: Use predefined rules to select the delta change for the valve and comparison case.
4. **Apply Delta Simultaneously**: Update all four tanks with the delta vector, clamping negative values to zero.
5. **Verify Results**: Ensure the comparison case matches the initial state and deltas align with observed patterns.

## Retrieved Lessons
- **Valve Delta Rules**: For V1 (A-B), HIGH comparison applies delta [-1, 0, +1, -1]. This rule is derived from observed trajectories (H02, H08, H10).
- **Simultaneous Updates**: All four tanks are adjusted at once using the same delta vector, regardless of valve connections.
- **Clamping Mechanism**: Negative results are set to zero to ensure nonnegative levels.

## Execution Checklist
- **Check Valve Specification**: Confirm the action is V1, V2, or V3.
- **Validate Comparison Case**: For V1, ensure A > B (HIGH), A = B (EQUAL), or A < B (LOW).
- **Apply Delta Vector**: Use the rule for V1 HIGH: [-1, 0, +1, -1].
- **Compute New Levels**:
  - A: max(0, 3 + (-1)) = 2
  - B: max(0, 1 + 0) = 1
  - C: max(0, 7 + 1) = 8
  - D: max(0, 0 + (-1)) = 0
- **Output Result**: [2, 1, 8, 0]

## Cautions
- **Assumed Delta Rules**: The delta vector for V1 HIGH is based on historical data (H02, H08, H10). Unverified cases may vary.
- **Clamping Behavior**: Always clamp negative values to zero, even if not explicitly mentioned in the initial state.
- **No Cross-Valve Interference**: Only the specified valve's delta is applied; other valves remain inactive.

Current observations and environment feedback always override this skill.