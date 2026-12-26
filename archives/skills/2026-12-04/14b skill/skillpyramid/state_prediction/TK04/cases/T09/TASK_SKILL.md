# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve (V1, V2, or V3), using comparison states (HIGH/LOW/EQUAL) and valve-specific change patterns.

## Possible Strategies
1. Identify the valve's connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of connected tanks to determine the comparison state
3. Apply the pre-defined change pattern for the valve and comparison state
4. Clamp any negative levels to 0

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Provides core logic for comparing connected tanks (e.g., EQUAL for C=5 and D=5 in this case)
- **state-prediction-tk04-h18**: Confirms that for V3 with EQUAL comparison, D increases by +1 (e.g., [13,6,7,7] → [13,6,7,8])
- **state-prediction-tk04-h01**: Validates that V3 EQUAL consistently increases D by +1

## Execution Checklist
1. Confirm the valve action is V3 and the connected tanks are C and D
2. Verify the comparison state is EQUAL (C=5, D=5)
3. Apply the rule: For V3 EQUAL, increase D by +1
4. Ensure no other tanks are modified (A, B, C remain unchanged)
5. Clamp any negative levels to 0 (not needed here)
6. Final levels: [8, 1, 5, 6]

## Cautions
- Valve change patterns are fixed but must be inferred from trajectory-specific rules
- Only the specified valve (V3) is active; other valves remain closed
- Negative levels are clamped to 0 after applying changes
- Unobserved cases (e.g., V3 HIGH) require further validation

Current observations and environment feedback always override this skill.