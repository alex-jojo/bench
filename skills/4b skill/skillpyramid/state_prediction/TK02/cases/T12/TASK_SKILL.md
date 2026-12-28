# Valve V1 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening valve V1 with a LOW comparison case, based on pre-defined delta vectors from observed trajectories.

## Possible Strategies
1. **Identify Valve**: Confirm the valve is V1 (assigned to tanks A and B).
2. **Determine Comparison Case**: Compare tanks A and B. Since A=4 < B=8, the comparison is LOW.
3. **Retrieve Delta Vector**: Use the delta vector for V1 in LOW case: [1, 0, 0, 0] (from trajectories H03, H02, H13).
4. **Apply Delta**: Add the delta vector to the current levels [4, 8, 5, 6].
5. **Clamp Negative Values**: Ensure all tanks remain non-negative.

## Retrieved Lessons
- **Delta Vector for V1 LOW**: [+1, 0, 0, 0] (confirmed in trajectories H03, H02, H13).
- **Comparison Case Mapping**: LOW (A < B) triggers the V1 LOW rule.
- **Clamping Rule**: All updated values are clamped to zero if negative.

## Execution Checklist
1. **Confirm Valve**: Action is V1 (valve assigned to A and B).
2. **Compare A/B**: A=4 < B=8 → comparison_case = LOW.
3. **Apply Delta**: 
   - A: 4 + 1 = 5
   - B: 8 + 0 = 8
   - C: 5 + 0 = 5
   - D: 6 + 0 = 6
4. **Validate Results**: All values are non-negative, no clamping needed.

## Cautions
- Ensure delta vectors are correctly mapped from the rules table.
- Clamp values after all updates if any tank becomes negative.
- This skill assumes the delta vector for V1 LOW is [+1, 0, 0, 0], which is supported by multiple trajectories but may vary in untested scenarios.
- Current observations and environment feedback always override this skill.