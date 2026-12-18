# Valve Delta Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case (HIGH, EQUAL, LOW) between its connected tanks. This skill applies fixed delta vectors derived from observed patterns.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) and its connected tanks.
2. **Determine the comparison case**:
   - For V1 (A-B): Compare A and B
   - For V2 (B-C): Compare B and C
   - For V3 (C-D): Compare C and D
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right
3. **Retrieve the delta vector** for the valve and comparison case:
   - V1 HIGH: `[+1, 0, +1, 0]`
   - V1 LOW: `[-1, 0, -1, 0]`
   - V2 HIGH: `[0, +1, 0, +1]`
   - V2 LOW: `[0, -1, 0, +1]`
   - V3 HIGH: `[0, 0, +1, -1]`
   - V3 LOW: `[0, 0, -1, +1]`
4. **Apply the delta vector** to all four tanks simultaneously:
   - `[A', B', C', D'] = [max(0, A + delta[0]), max(0, B + delta[1]), max(0, C + delta[2]), max(0, D + delta[3])]`

## Retrieved Lessons
- **Valve V3 HIGH (C > D)**: Delta vector `[0, 0, +1, -1]` (from `state-prediction-tk01-h13`)
- **Clamping to zero**: Ensure all tank levels are non-negative after applying deltas
- **Comparison case determination**: Always use the original `before` state for comparison

## Execution Checklist
1. Confirm the specified valve is V3
2. Verify the comparison case is HIGH (C > D)
3. Apply delta vector `[0, 0, +1, -1]` to the initial levels [5, 7, 6, 2]
4. Clamp any negative values to zero

## Cautions
- **Delta vector assumptions**: Rules for HIGH cases may have untested edge cases
- **Clamping behavior**: Always ensure final levels are non-negative
- **Comparison case**: Use the original `before` state, not updated values

Current observations and environment feedback always override this skill.