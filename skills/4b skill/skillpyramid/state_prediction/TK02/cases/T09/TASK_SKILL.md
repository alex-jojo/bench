# Predict Water Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve based on comparison cases and fixed delta rules.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) from the action input.
2. **Determine the comparison case** by comparing the assigned tanks before the valve opens.
3. **Retrieve the delta vector** for the valve and comparison case from validated rules.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values** to zero after applying the delta.

## Retrieved Lessons
- **V3 (C/D) with LOW (C < D)**: Delta vector is `[-1, 0, -1, 0]` (from state-prediction-tk02-h03 and state-prediction-tk02-h13).
- **Clamping**: All resulting levels must be nonnegative; set to zero if negative.

## Execution Checklist
1. **Confirm valve identity**: The action input specifies "V3".
2. **Compare assigned tanks**: For V3, compare C (third tank) and D (fourth tank). Given before [8, 6, 1, 2], C=1 < D=2 → **LOW**.
3. **Apply delta vector**: Use `[-1, 0, -1, 0]` for V3 LOW.
4. **Update all tanks**:
   - A: 8 + (-1) = 7
   - B: 6 + 0 = 6
   - C: 1 + (-1) = 0
   - D: 2 + 0 = 2
5. **Clamp values**: All values are nonnegative, so no changes needed.

## Cautions
- Delta vectors are environment-specific and derived from observed trajectories. Avoid assuming values not explicitly provided.
- Conflicts in delta vectors (e.g., step 5 in state-prediction-tk02-h03) may indicate errors or untested cases. Use only validated rules.
- Always prioritize the benchmark's defined rules over internal assumptions.

Current observations and environment feedback always override this skill.