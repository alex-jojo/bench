# Valve Action Prediction for TK05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) using predefined delta vectors that depend on pairwise comparisons between assigned tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the specified valve and its assigned tank pair.
2. Compare the assigned tanks to determine the relationship (HIGH, EQUAL, LOW).
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-comparisons**: Confirms the generalized framework for applying delta vectors based on valve-comparison-case pairs. Requires a rule table mapping these pairs to specific deltas.
- **state-prediction-tk05-h20**: Provides observed deltas for V2 (LOW → [A+1, B, C+1, D]) but notes that V2's EQUAL case is unobserved.
- **state-prediction-tk05-h09**: Confirms a specific delta for V2's EQUAL case: [-1, 0, +1, -1], derived from trajectory H09.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V2 (assigned to B and C).
2. **Determine Comparison Case**: Check if B and C are EQUAL (given in the task instruction).
3. **Retrieve Delta Vector**: Use the rule table to find the delta for V2 and EQUAL case. Based on trajectory H09, this is [-1, 0, +1, -1].
4. **Apply Delta Vector**: 
   - A: 9 + (-1) = 8
   - B: 5 + 0 = 5
   - C: 5 + 1 = 6
   - D: 7 + (-1) = 6
5. **Clamp Negatives**: All resulting values are non-negative.

## Cautions
- Assumes the rule table includes a defined delta for V2 EQUAL case. If not, this skill cannot proceed.
- Unobserved cases (e.g., V2 EQUAL in other trajectories) may have different deltas.
- Only one valve is opened at a time; other valves remain inactive.

Current observations and environment feedback always override this skill.