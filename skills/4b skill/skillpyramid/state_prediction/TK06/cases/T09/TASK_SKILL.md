# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve based on tank comparison cases.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its assigned tanks.
2. Compare the left and right tanks in the valve's assigned pair to determine the comparison case (LOW, EQUAL, or HIGH).
3. Retrieve the delta vector for the valve and comparison case from established rules.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp all tank levels to zero or higher if necessary.

## Retrieved Lessons
- **Valve-delta-rule-inference**: Maps tank comparisons to delta vectors for all valves.
- **Valve-delta-rule-abstraction**: Generalizes delta application across all tanks and valves.

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve (V3 in this case).
2. **Determine Comparison Case**: 
   - Valve V3 is assigned to tanks C and D.
   - Current levels: C=7, D=5 → C > D → **HIGH** comparison case.
3. **Retrieve Delta Vector**: 
   - For V3 HIGH, delta vector is `[0, 0, -1, +1]` (from state-prediction-tk06-h15).
4. **Apply Delta Vector**:
   - A: 1 + 0 = 1
   - B: 5 + 0 = 5
   - C: 7 + (-1) = 6
   - D: 5 + 1 = 6
5. **Clamp Values**: All values are non-negative, so no changes are needed.

## Cautions
- Assumes consistent rule application; may require manual delta lookup for unknown cases.
- Inconsistent delta vectors (e.g., V3 LOW vs. HIGH) may require manual verification.
- Always prioritize environment feedback over pre-defined rules when conflicts arise.

Current observations and environment feedback always override this skill.