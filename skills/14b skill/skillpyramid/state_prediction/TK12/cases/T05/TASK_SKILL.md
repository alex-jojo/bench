# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3), based on the comparison state (HIGH, LOW, EQUAL) of the valve's assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the comparison state
3. Apply the fixed change pattern for the valve and comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison-states**: Valve behavior is determined by comparing assigned tanks and applying predefined changes based on the comparison result (HIGH, LOW, EQUAL). Changes must be applied simultaneously.
- **state-prediction-tk12-h05**: For V3, when C = D (EQUAL), opening the valve increases C by 1 and leaves D unchanged. Other tanks (A, B) remain unchanged.
- **state-prediction-tk12-h10**: For V3, when C < D (LOW), A and B increase by 1, C decreases by 1, and D remains unchanged. This suggests that changes to A/B depend on the comparison state.

## Execution Checklist
1. Confirm the valve action is V3 (assigned to C and D)
2. Verify the comparison state is EQUAL (C and D levels are equal)
3. Apply the rule: When V3 is opened and C = D, increase C by 1 and leave D unchanged. A and B remain unchanged.
4. Clamp any negative levels to zero (not needed in this case)
5. Return the new levels: [A, B, C+1, D]

## Cautions
- Valve change patterns are fixed but not explicitly provided in context. Use trajectory-based rules from retrieved skills.
- Zero-clamping must be explicitly enforced for negative results (not needed here).
- Comparison state determination is critical for correct pattern application.

Current observations and environment feedback always override this skill.