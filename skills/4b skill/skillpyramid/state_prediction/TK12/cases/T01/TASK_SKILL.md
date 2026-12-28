# Valve V2 Low Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a comparison case of LOW (B < C).

## Possible Strategies
1. **Identify Valve**: Confirm the active valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B and C levels. If B < C, the case is LOW.
3. **Retrieve Delta Vector**: Use the delta vector for V2 in LOW case from validated rules.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Values**: Ensure all tank levels are non-negative.

## Retrieved Lessons
- **Valve Rule Abstract Pattern**: Framework for applying valve-specific rules based on tank comparisons.
- **State Prediction TK12-H11**: Confirms V2-LOW delta vector as `[0, 0, +1, 0]` (B remains, C increases by 1, D stays same).

## Execution Checklist
1. **Confirm Valve**: The action is explicitly "V2".
2. **Compare B and C**: Check if B < C (LOW case).
3. **Apply Delta**: Use delta `[0, 0, +1, 0]` for V2-LOW.
4. **Update Tanks**:
   - A: max(0, 4 + 0) = 4
   - B: max(0, 3 + 0) = 3
   - C: max(0, 4 + 1) = 5
   - D: max(0, 4 + 0) = 4
5. **Validate Output**: Ensure all values are non-negative and match the delta application.

## Cautions
- Ensure the comparison is strictly between B and C tanks.
- Verify the delta vector matches the valve and comparison case.
- Clamping to zero is mandatory for negative results.
- Discrepancies in retrieved skills (e.g., conflicting delta vectors) require further evidence resolution.
- Current observations and environment feedback always override this skill.