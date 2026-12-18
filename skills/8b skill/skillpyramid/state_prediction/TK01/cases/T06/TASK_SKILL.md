# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. Identify the target valve (V2) and its connected tanks (B and C).
2. Determine the comparison case (HIGH) by comparing B and C levels.
3. Retrieve the delta vector for V2's HIGH case from validated rules.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve Delta Rules**: For V2's HIGH case (B > C), the delta vector is `[0, +1, -1, 0]` (B increases by 1, C decreases by 1, others unchanged).
- **Comparison Logic**: HIGH means the left tank (B) exceeds the right (C).
- **Simultaneous Updates**: All four tanks are updated at once using the delta vector.
- **Zero Clamping**: Resulting levels below zero are set to zero.

## Execution Checklist
- **Identify Valve**: Confirm action is V2.
- **Compare Tanks**: B=8, C=3 → HIGH (B > C).
- **Apply Delta**: Use `[0, +1, -1, 0]` for V2-HIGH.
- **Calculate New Levels**:
  - A: 4 + 0 = 4
  - B: 8 + 1 = 9
  - C: 3 - 1 = 2
  - D: 7 + 0 = 7
- **Clamp Values**: All values are non-negative.

## Cautions
- Ensure the delta vector matches the validated rule for V2-HIGH.
- Verify the comparison case is correctly determined before applying deltas.
- No other valves are active; only V2's effect is applied.
- The delta vector `[0, +1, -1, 0]` is explicitly validated for V2-HIGH in multiple skills.

Current observations and environment feedback always override this skill.