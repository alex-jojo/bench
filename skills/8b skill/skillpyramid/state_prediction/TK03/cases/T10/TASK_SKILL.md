# Valve State Prediction (TK03-H06)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on a comparison case between its connected tanks.

## Possible Strategies
1. Identify the activated valve (V3 in this case)
2. Compare the levels of the tanks connected to the valve (C and D)
3. Apply the predefined delta vector for V3 with LOW comparison case
4. Update all four tanks simultaneously with zero-bound constraint

## Retrieved Lessons
- **Valve Delta Vectors**: V3 LOW case uses [-1, +1, +1, 0] (confirmed across multiple skills)
- **Comparison Logic**: LOW means left tank (C) < right tank (D)
- **Zero-Bound Rule**: Clamp negative values to zero after applying deltas

## Execution Checklist
1. **Valve Identification**: Confirmed as V3 (connects C and D)
2. **Comparison Case**: C=5 < D=8 → LOW
3. **Delta Vector**: [-1, +1, +1, 0] (from multiple skill sources)
4. **Simultaneous Update**:
   - A: max(0, 0 + (-1)) = 0
   - B: max(0, 0 + 1) = 1
   - C: max(0, 5 + 1) = 6
   - D: max(0, 8 + 0) = 8

## Cautions
- Assumes delta vectors are defined for all valve-comparison combinations
- Requires exact comparison case determination between connected tanks
- Zero-bound constraint applies to all tanks

Current observations and environment feedback always override this skill.