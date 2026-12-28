# Valve Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after activating a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is specified (V1, V2, or V3).
2. **Determine Comparison Case**: Compare the left and right tanks of the active valve. Use HIGH, EQUAL, or LOW based on their values.
3. **Retrieve Delta Vector**: Use the rule table to find the delta vector for the valve and comparison case.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Values**: Ensure all tank levels are non-negative.

## Retrieved Lessons
- **valve-rule-abstract-pattern**: Framework for applying valve-specific rules.
- **state-prediction-tk12-h18**: Trajectory-based analysis confirms V3 in HIGH (C > D) has delta [0, 0, -1, 0].
- **state-prediction-tk12-h11**: V3 in HIGH (C > D) has delta [0, +1, -1, 0].

## Execution Checklist
1. **Identify Valve**: The specified valve is V3 (C and D).
2. **Compare Tanks**: C = 9, D = 1 → C > D → HIGH.
3. **Apply Delta**: Use delta [0, +1, -1, 0] (from h11) for V3 in HIGH.
4. **Update Tanks**:
   - A: 5 + 0 = 5
   - B: 4 + 1 = 5
   - C: 9 - 1 = 8
   - D: 1 + 0 = 1
5. **Clamp Values**: All values are non-negative.

## Cautions
- Assumes the rule table exists and is accessible.
- Requires accurate comparison_case determination to retrieve the correct delta vector.
- Discrepancies in retrieved skills (e.g., conflicting delta vectors) may indicate incomplete or inconsistent data. Prioritize the most relevant skill (e.g., h11 for V3 in HIGH).