# Valve State Prediction for TK12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve based on pre-defined comparison rules and fixed delta vectors.

## Possible Strategies
1. **Identify the Valve**: Extract the valve from the action parameter (e.g., "V1").
2. **Determine Comparison Case**: Compare the assigned tanks of the valve (e.g., A-B for V1) to determine the case (HIGH, EQUAL, LOW).
3. **Retrieve Delta Vector**: Use the rule table to find the delta vector for the valve and comparison case.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Negative Values**: Ensure all tank levels are non-negative by clamping to zero if necessary.

## Retrieved Lessons
- **valve-rule-abstract-pattern**: Framework for applying valve-specific rules triggered by tank comparisons.
- **state-prediction-tk12-h11**: Delta vector for V1 in EQUAL case is `[-1, +1, 0, 0]`.
- **state-prediction-tk12-h08**: Delta vectors are applied to all four tanks, even if they are not directly assigned to the valve.

## Execution Checklist
1. **Identify Valve**: Confirm the active valve is "V1".
2. **Compare Assigned Tanks**: For V1 (A-B), compare A and B. Since the comparison is EQUAL, use the delta vector for EQUAL.
3. **Apply Delta Vector**: 
   - A: 1 + (-1) = 0
   - B: 1 + 1 = 2
   - C: 8 + 0 = 8
   - D: 6 + 0 = 6
4. **Clamp Values**: All values are non-negative, so no changes are needed.

## Cautions
- Delta vectors are derived from the rule table and must be validated by evidence.
- The comparison case must be precomputed based on the current tank levels.
- If the delta vector affects non-assigned tanks, it may indicate an inconsistency in the rule table.
- Current observations and environment feedback always override this skill.