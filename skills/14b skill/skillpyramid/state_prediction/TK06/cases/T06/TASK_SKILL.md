# Valve Action Prediction Based on Comparison Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3), using predefined delta vectors that depend on the comparison case (HIGH, LOW, EQUAL) between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tanks:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. Determine the comparison case between the assigned tanks using the "before" state:
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
3. Retrieve the delta vector from a predefined rule table based on the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-cases**: Confirms the general process of using comparison cases to select delta vectors for valve actions.
- **state-prediction-tk06-h15**: Demonstrates that V1's LOW case applies a delta of `[-1, 0, 0, 0]` (A decreases by 1). This implies that for V1's HIGH case, the delta might be the inverse (B decreases by 1), though this is inferred.
- **state-prediction-tk06-h05**: Shows V2's HIGH and LOW cases using deltas like `[0, 0, +1, -1]` (C increases, D decreases), suggesting that deltas are valve-specific and depend on the comparison case.

## Execution Checklist
1. **Identify the valve** (V1, V2, or V3) and its assigned tanks.
2. **Compare the assigned tanks** in the "before" state to determine the comparison case (HIGH, LOW, EQUAL).
3. **Retrieve the delta vector** from the rule table for the valve and comparison case.
4. **Apply the delta vector** to all four tanks simultaneously:
   - A: before[0] + delta[0]
   - B: before[1] + delta[1]
   - C: before[2] + delta[2]
   - D: before[3] + delta[3]
5. **Clamp any negative values** to zero using `max(0, value)`.

## Cautions
- **Rule Table Dependency**: This skill assumes access to a predefined rule table mapping [valve][comparison_case] to delta vectors. Without this table, accurate predictions cannot be made.
- **Unobserved Cases**: Some comparison cases (e.g., V1 HIGH, V2 EQUAL) may lack explicit rule definitions in the provided examples. These should be treated as unknown until validated by additional evidence.
- **Zero-Clamping**: Always ensure that tank levels are clamped to zero after applying the delta to avoid negative values.

Current observations and environment feedback always override this skill.