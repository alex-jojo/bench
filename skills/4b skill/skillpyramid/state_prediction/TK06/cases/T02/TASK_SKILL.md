# Valve-Driven Tank Level Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2, given the initial levels and comparison result.

## Possible Strategies
1. **Evaluate the comparison** between tanks B and C before opening V2.
2. **Apply V2's fixed effect** based on the comparison (LOW in this case).
3. **Update tank levels** for B and C, ensuring no negative values.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: For V2 (B and C), if B < C (LOW), C decreases by 1, B remains unchanged.
- **Valve-Driven Tank Level Adjustments**: V2 affects only B and C, with changes based on the comparison between them.

## Execution Checklist
- **Current Levels**: [A, B, C, D] = [5, 2, 4, 0]
- **Comparison**: B (2) < C (4) → LOW
- **Apply V2 Effect**: 
  - B remains unchanged (2)
  - C decreases by 1 (4 → 3)
- **Clamp Values**: All levels are non-negative, so no changes needed.

## Cautions
- Assumes the comparison is evaluated before valve activation.
- Does not account for dynamic changes during valve operation.
- Conflicts in retrieved skills may arise from different scenarios (e.g., multiple valves active), but this skill focuses on single-valve activation.