# Valve Action Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the pre-action comparison between connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. **Identify Valve Assignment**: Determine which tanks are connected to the specified valve (V1: A-B, V2: B-C, V3: C-D).
2. **Evaluate Comparison**: Compare the levels of the connected tanks to determine the comparison state (HIGH, EQUAL, LOW).
3. **Apply Deterministic Adjustments**: Use the fixed four-tank change pattern for the valve and comparison state.
4. **Clamp Values**: Ensure all tank levels are non-negative (set to zero if negative).

## Retrieved Lessons
- **Valve Comparison Adjustment**: Each valve has a fixed four-tank change pattern for each comparison case (HIGH, EQUAL, LOW). For V2 (B-C), HIGH means B > C, and the adjustment is B increases by 1, C remains unchanged.
- **State Prediction H10**: For V2 HIGH (B > C), B increases by 1, C remains the same. This aligns with the valve-comparison-adjustment rules.
- **State Prediction H05**: Confirms that V2 LOW (B < C) involves B decreasing and C increasing, reinforcing the consistency of comparison-driven adjustments.

## Execution Checklist
1. **Verify Valve Assignment**: Confirm the valve (V2) connects tanks B and C.
2. **Compare Levels**: Check B (9) vs. C (5). Since B > C, the comparison is HIGH.
3. **Apply Adjustments**:
   - **B**: Increase by 1 → 9 + 1 = 10
   - **C**: Remain unchanged → 5
   - **A and D**: No change (no direct connection to V2)
4. **Clamp Values**: All levels are non-negative, so no adjustment needed.
5. **Output Result**: Final levels [4, 10, 5, 7].

## Cautions
- Assumes the fixed adjustment rules for V2 HIGH are consistent (B increases, C unchanged).
- No evidence of indirect effects on A or D, but the problem states changes apply to all tanks. If additional effects exist, they are not specified in retrieved skills.
- Ensure no negative values are present (already satisfied in this case).