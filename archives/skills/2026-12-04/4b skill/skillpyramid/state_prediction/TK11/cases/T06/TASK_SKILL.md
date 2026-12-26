# Valve Effect Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V3 based on the comparison between tanks C and D before activation.

## Possible Strategies
1. Identify the tanks affected by V3 (C and D).
2. Compare the levels of C and D to determine the comparison result (LOW, EQUAL, or HIGH).
3. Apply V3's fixed effect based on the comparison result.
4. Update the levels of C and D accordingly, ensuring non-negative values.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: V3's effect depends on the comparison between C and D. For LOW (C < D), C increases by 1 and D remains unchanged.
- **Valve Effects Inferred from Trajectory**: V3's effect for LOW (C < D) is consistent with increasing C by 1 and leaving D unchanged.
- **Valve Effect Determination Based on Tank Comparison**: V3's effect for LOW (C < D) aligns with the rule that C increases by 1 while D remains the same.

## Execution Checklist
- **Compare C and D**: Check if C < D (LOW), C == D (EQUAL), or C > D (HIGH).
- **Apply V3's Effect**: 
  - If LOW (C < D): Increase C by 1, D remains the same.
  - If EQUAL (C == D): Increase C by 1, decrease D by 1.
  - If HIGH (C > D): Decrease C by 1, D remains the same.
- **Update Levels**: Apply the changes to C and D simultaneously.
- **Clamp Values**: Ensure all tank levels are non-negative (set to 0 if below zero).

## Cautions
- Ensure the comparison is between the correct tanks (C and D) for V3.
- Verify that the effect application aligns with the specified comparison (LOW in this case).
- Cross-check with observed trajectories to resolve inconsistencies in valve effects.
- If the comparison result is unclear, re-evaluate the initial tank levels.