# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve based on comparison cases and fixed delta rules.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks.
2. Compare the left tank to the right tank to determine the comparison case (HIGH, EQUAL, LOW).
3. Retrieve the pre-defined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, ensuring levels are clamped to zero if negative.

## Retrieved Lessons
- **Valve V1 (A-B)**: For comparison case LOW (A < B), the delta vector is `[0, +1, 0, 0]` (B increases by 1, others unchanged). This is derived from observed examples in the trajectory data.
- **Delta Application**: All four tanks are updated simultaneously using the delta vector, regardless of direct connection to the valve.
- **Zero-Clamping**: If any tank level drops below zero after applying the delta, it is set to zero.

## Execution Checklist
1. **Confirm Valve Identity**: The specified valve is V1, which connects tanks A and B.
2. **Evaluate Comparison Case**: Compare A (2) and B (5). Since 2 < 5, the comparison case is LOW.
3. **Retrieve Delta Vector**: For V1 and LOW case, the delta vector is `[0, +1, 0, 0]`.
4. **Apply Deltas**: 
   - A: 2 + 0 = 2
   - B: 5 + 1 = 6
   - C: 7 + 0 = 7
   - D: 5 + 0 = 5
5. **Clamp Levels**: All values are non-negative, so no clamping is needed.

## Cautions
- Ensure the delta vector is correctly retrieved for the specified valve and comparison case.
- Verify that all four tanks are updated simultaneously to maintain consistency.
- If the comparison case is not explicitly covered by the rules, the skill may not provide accurate predictions.

Current observations and environment feedback always override this skill.