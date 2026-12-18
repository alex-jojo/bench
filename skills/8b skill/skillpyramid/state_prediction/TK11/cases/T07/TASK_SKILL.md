# Predict Tank Levels After Opening Valve V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the water levels in four tanks after opening valve V2 with an EQUAL comparison case between connected tanks B and C.

## Possible Strategies
1. Confirm valve V2 activation and EQUAL comparison between tanks B and C.
2. Retrieve the delta vector for V2/EQUAL case from the shared rules.
3. Apply the delta vector to all four tanks simultaneously.
4. Clamp any tank level below zero to zero.

## Retrieved Lessons
- **Valve Delta Rules**: For V2 (B-C) with EQUAL comparison, the delta vector is [A+1, B-1, C 0, D+1].
- **Delta Application**: Update all four tanks (A, B, C, D) using the retrieved delta vector.
- **Zero Clamping**: Ensure no tank level falls below zero after applying the delta.

## Execution Checklist
- **Confirm Valve**: Ensure the specified valve is V2.
- **Verify Comparison**: Check that B and C tanks have equal levels (4 and 4 in this case).
- **Retrieve Delta**: Use delta vector [1, -1, 0, 1] for V2/EQUAL.
- **Apply Delta**: 
  - A: 9 + 1 = 10
  - B: 4 - 1 = 3
  - C: 4 + 0 = 4
  - D: 2 + 1 = 3
- **Clamp Values**: All values are non-negative, so no clamping needed.

## Cautions
- Assumes the rule table is available and correctly defines delta vectors.
- Requires exact comparison case matching (EQUAL in this case).
- Only the specified valve (V2) is active; other valves remain unchanged.

Current observations and environment feedback always override this skill.