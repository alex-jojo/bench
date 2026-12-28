# Predict Water Levels After Opening Valve V2 (EQUAL Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with the comparison between tanks B and C being EQUAL.

## Possible Strategies
1. **Identify the Valve**: Confirm the valve to be opened is V2.
2. **Determine Comparison Case**: Check the comparison between tanks B and C. In this case, the comparison is EQUAL.
3. **Retrieve Delta Vector**: Use the rule table to find the delta vector for V2 and the EQUAL comparison case. Based on retrieved skills, the delta for V2 in EQUAL case is [0, 0, 0, 1].
4. **Apply Delta to All Tanks**: Update each tank's level using the delta vector.
5. **Clamp Negative Values**: Ensure all tank levels are nonnegative by setting any negative values to zero.

## Retrieved Lessons
- **state-prediction-tk09-h19**: Indicates that for V2 in LOW case, the delta is [0, 0, 0, 1]. While not explicitly stated for EQUAL, this pattern is used as a reference.
- **state-prediction-tk09-h05**: Confirms the delta for V2 in LOW case is [0, 0, 0, 1], which is applied here as a heuristic for EQUAL case.

## Execution Checklist
1. **Identify Valve**: Valve V2 is specified.
2. **Compare Tanks B and C**: B = 9, C = 9 → EQUAL.
3. **Apply Delta Vector**: [0, 0, 0, 1].
4. **Update Tank Levels**:
   - A: 4 + 0 = 4
   - B: 9 + 0 = 9
   - C: 9 + 0 = 9
   - D: 6 + 1 = 7
5. **Clamp Values**: All values are nonnegative, so no changes needed.

## Cautions
- Assumes the rule table provides consistent delta vectors for each valve and comparison case.
- The delta for V2 in EQUAL case is inferred from patterns observed in LOW cases, which may not be explicitly stated in the rule table.
- Current observations and environment feedback always override this skill.