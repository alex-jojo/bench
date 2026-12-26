# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison case (HIGH, EQUAL, LOW) between the valve's assigned tanks and predefined delta vectors.

## Possible Strategies
1. Identify the specified valve and its assigned tank pair (V1: A-B, V2: B-C, V3: C-D).
2. Compare the assigned tanks' levels to determine the case (HIGH, EQUAL, LOW).
3. Apply the corresponding delta vector from observed rules (e.g., V2 EQUAL → [-1, 0, +1, -1] based on H09).
4. Clamp negative values to zero after applying deltas.

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: Confirms that each valve-comparison case has a fixed delta vector, which must be applied to all four tanks simultaneously.
- **state-prediction-tk05-h09**: Provides explicit rules for V2 EQUAL ([-1, 0, +1, -1]) observed in trajectory steps.
- **state-prediction-tk05-h20**: Highlights that V2's EQUAL case is unobserved in some data but may be inferred from similar comparison logic.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V2 (assigned to B-C).
2. **Determine Comparison Case**: Check if B and C are EQUAL (given in the initial observation).
3. **Apply Delta Vector**: Use the rule from **state-prediction-tk05-h09** for V2 EQUAL: `[-1, 0, +1, -1]`.
4. **Update Levels**: Calculate new levels:
   - A: 3 + (-1) = 2
   - B: 4 + 0 = 4
   - C: 4 + 1 = 5
   - D: 8 + (-1) = 7
5. **Clamp Negatives**: All values are non-negative, so no adjustment needed.

## Cautions
- Assumes the delta vector for V2 EQUAL is [-1, 0, +1, -1] (from H09). If no rule is observed for this case, the prediction may be uncertain.
- Does not account for unobserved valve-comparison cases (e.g., V2 HIGH or EQUAL in other trajectories).
- Requires explicit delta vectors for all valve-comparison cases to ensure accuracy.

Current observations and environment feedback always override this skill.