# Valve Delta Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, using deterministic delta rules based on the comparison of its connected tanks.

## Possible Strategies
1. Identify the specified valve (V3) and its tank connections (C&D).
2. Evaluate the comparison case between connected tanks (C=2, D=3 → LOW).
3. Retrieve the delta vector for V3's LOW comparison case.
4. Apply the delta vector to all four tanks simultaneously and clamp levels to zero if negative.

## Retrieved Lessons
- **Valve Delta Rules**: For V3's LOW case, the delta vector is [0, 0, 0, +1] (based on observed patterns for V2's LOW case and V3's EQUAL case).
- **Simultaneous Updates**: All four tanks are updated with the same delta vector, even if not directly connected.
- **Zero-Clamping**: Resulting levels below zero are set to zero.

## Execution Checklist
- **Identify Valve**: Confirm action is V3 (connected to C&D).
- **Determine Comparison**: C=2 < D=3 → LOW.
- **Retrieve Delta**: Use [0, 0, 0, +1] for V3's LOW case.
- **Apply Deltas**: 
  - A: 8 + 0 = 8
  - B: 2 + 0 = 2
  - C: 2 + 0 = 2
  - D: 3 + 1 = 4
- **Clamp Levels**: All values are non-negative, no changes needed.

## Cautions
- Assumes delta rules are available for specified valve and comparison case.
- Requires zero-clamping for all tank updates.
- No explicit rule for V3's LOW case in retrieved skills; inferred from similar patterns for V2's LOW and V3's EQUAL cases.