# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A, B, C, D after opening a specified valve, based on tank comparisons and valve-specific delta rules.

## Possible Strategies
1. Identify the valve and its assigned tanks
2. Compare the assigned tanks to determine the comparison case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From *valve-action-rule-application-based-on-tank-comparisons*: The procedural schema for applying delta vectors based on valve assignments and comparison cases.
- From *state-prediction-tk01-h14*: For V2 in HIGH (B > C) case, the delta vector is [0, +1, 0, +1] (increases B and D by 1).
- From *state-prediction-tk01-h15*: V2's behavior in LOW (B < C) case decreases B by 1, increases C by 1, and decreases D by 1.

## Execution Checklist
1. **Identify valve**: Confirm the valve is V2 (assigned to B and C).
2. **Compare tanks**: Check B (8) vs. C (3) → HIGH (B > C).
3. **Retrieve delta**: Use the rule from *state-prediction-tk01-h14*: [0, +1, 0, +1].
4. **Apply delta**:
   - A: 4 + 0 = 4
   - B: 8 + 1 = 9
   - C: 3 + 0 = 3
   - D: 7 + 1 = 8
5. **Clamp values**: All results are non-negative.

## Cautions
- This solution assumes the rule for V2 in HIGH case (from *state-prediction-tk01-h14*) is applicable here.
- If no rule exists for the observed comparison case, the prediction may be incorrect.
- Ensure the delta vector is consistent with the valve's assigned tanks and the comparison case.

Current observations and environment feedback always override this skill.