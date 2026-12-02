# Predict V3 Effect Based on Equal Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 when the C-D comparison is EQUAL.

## Possible Strategies
1. **Evaluate Comparison**: Confirm the C-D comparison is EQUAL (C = D).
2. **Apply V3 Delta**: Use the fixed delta changes for V3 when the comparison is EQUAL.
3. **Clamp Values**: Ensure all tank levels are non-negative.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons**: For V3 (C-D), EQUAL comparison triggers Δ = [0, 0, +1, 0].
- **State Prediction T12-H16**: Confirms that EQUAL comparisons for V3 increase C by 1 while keeping D unchanged.

## Execution Checklist
- **Check Comparison**: Verify C and D are equal (5 = 5 in this case).
- **Apply Delta**: 
  - A: 5 + 0 = 5
  - B: 4 + 0 = 4
  - C: 5 + 1 = 6
  - D: 5 + 0 = 5
- **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes valve effects are consistent across instances; verify against environment feedback.
- If the comparison were not EQUAL, different delta rules would apply (e.g., LOW or HIGH).
- The delta for V3 in EQUAL cases is derived from observed trajectories but may vary in untested scenarios.

Current observations and environment feedback always override this skill.