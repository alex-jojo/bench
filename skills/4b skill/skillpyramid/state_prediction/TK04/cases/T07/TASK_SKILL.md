# Valve V2 High State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a HIGH comparison case based on predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Confirm the specified valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B and C tanks. If B > C, use HIGH; if equal, use EQUAL; if B < C, use LOW.
3. **Retrieve Delta Vector**: Use the delta vector for V2 in the HIGH comparison case, derived from observed trajectories.
4. **Apply Delta to Tanks**: Update all four tanks simultaneously using the delta vector, clamping negative values to zero.

## Retrieved Lessons
- **Valve Comparison Logic**: Use HIGH when B > C (as in this case).
- **Delta Vector for V2-HIGH**: `[1, -1, 1, 0]` (from state-prediction-tk04-h15 and h11).

## Execution Checklist
1. **Confirm Valve**: The action is V2.
2. **Compare B and C**: B = 9, C = 1 → B > C → HIGH.
3. **Apply Delta Vector**: 
   - A: 7 + 1 = 8
   - B: 9 - 1 = 8
   - C: 1 + 1 = 2
   - D: 8 + 0 = 8
4. **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- Ensure the comparison is between tanks B and C for V2.
- Verify the delta vector matches the valve and comparison case. Unresolved cases (e.g., V3 in LOW) require additional data.
- Current observations and environment feedback always override this skill.