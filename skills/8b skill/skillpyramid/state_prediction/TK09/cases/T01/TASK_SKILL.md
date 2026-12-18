# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, and D after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve (V1, V2, or V3) is being opened.
2. **Determine Comparison Case**: Compare the levels of the tanks connected to the valve (A-B for V1, B-C for V2, C-D for V3) to determine if the case is HIGH, EQUAL, or LOW.
3. **Fetch Delta Vector**: Retrieve the fixed delta vector for the valve-comparison pair from established rules.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.
5. **Return Updated Levels**: Provide the new levels in [A, B, C, D] order.

## Retrieved Lessons
- **Valve V1 (A-B) HIGH Case**: Delta vector `[0, -1, +1, +1]` (from state-prediction-tk09-h13). 
  - Example: Before `[8,6,3,3]` → After `[8,5,4,4]` (B decreases by 1, C/D increase by 1).
- **Clamping Rule**: Ensure all tank levels are non-negative using `max(0, before[i] + delta[i])`.
- **Simultaneous Updates**: Apply deltas to all tanks at once, even if the valve connects only two tanks.

## Execution Checklist
1. **Valve Identification**: Confirm the action is `V1`.
2. **Comparison Case**: Check A (9) > B (7) → HIGH.
3. **Delta Vector**: Use `[0, -1, +1, +1]` for V1 HIGH.
4. **Apply Deltas**:
   - A: `9 + 0 = 9`
   - B: `7 - 1 = 6`
   - C: `7 + 1 = 8`
   - D: `8 + 1 = 9`
5. **Clamp Values**: All values are non-negative.
6. **Output**: `[9, 6, 8, 9]`

## Cautions
- **Delta Consistency**: Use only the delta vector explicitly defined for the valve-comparison pair (e.g., V1 HIGH).
- **Clamping**: Ensure no tank level falls below zero.
- **No Extrapolation**: Avoid applying rules from untested cases (e.g., V1 LOW or EQUAL).

Current observations and environment feedback always override this skill.