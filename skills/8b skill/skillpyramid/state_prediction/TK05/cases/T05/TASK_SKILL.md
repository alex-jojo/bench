# Predict Tank Levels After Valve Action

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in [A, B, C, D] order after opening a specified valve (V1, V2, or V3) with a given comparison case (HIGH, EQUAL, or LOW).

## Possible Strategies
1. **Identify Valve and Comparison Case**: Confirm the valve (V2) and comparison case (LOW) from the input.
2. **Retrieve Delta Vector**: Use the predefined delta for V2 and LOW case: [+1, 0, +1, 0].
3. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Valve V2 (B-C)**: For LOW (B < C), the delta vector is [+1, 0, +1, 0] (A↑1, C↑1).
- **Clamping**: Ensure all values are ≥0 after updates.

## Execution Checklist
- **Validate Input**: Confirm action is V2 and comparison is LOW.
- **Apply Delta Vector**: 
  - A: 3 + 1 = 4
  - B: 7 + 0 = 7
  - C: 10 + 1 = 11
  - D: 2 + 0 = 2
- **Output Result**: [4, 7, 11, 2]

## Cautions
- Assumes delta rules are correctly defined for V2 LOW case.
- No clamping needed as all values remain non-negative.
Current observations and environment feedback always override this skill.