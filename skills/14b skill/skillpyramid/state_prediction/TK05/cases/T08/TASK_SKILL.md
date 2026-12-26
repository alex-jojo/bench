# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison case (HIGH, EQUAL, LOW) between the valve's assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D).
2. Compare the assigned tanks to determine the relationship (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the valve and comparison case from a rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: Delta vectors depend on the valve and comparison case (e.g., V3 LOW → [0, -1, +1, +1]).
- **state-prediction-tk05-h20**: Confirmed V3 LOW case applies [0, -1, +1, +1] to tanks.
- **state-prediction-tk05-h10**: Confirmed V3 LOW case affects B, C, and D with deltas [-1, +1, +1].

## Execution Checklist
1. **Identify Valve**: Confirm action is V3 (assigned to C-D).
2. **Determine Comparison Case**: Check if C < D (LOW), which matches the provided "LOW" comparison.
3. **Retrieve Delta Vector**: For V3 LOW, use [0, -1, +1, +1] (from h20 and h10).
4. **Apply Delta Vector**:
   - A: 5 + 0 = 5
   - B: 4 + (-1) = 3
   - C: 4 + 1 = 5
   - D: 5 + 1 = 6
5. **Clamp Values**: All results are non-negative, so no adjustment needed.

## Cautions
- Ensure the rule table matches the observed behavior for the valve-comparison-case pair.
- Only apply deltas to the specified valve; other valves remain inactive.
- Negative tank levels must be clamped to zero.

Current observations and environment feedback always override this skill.