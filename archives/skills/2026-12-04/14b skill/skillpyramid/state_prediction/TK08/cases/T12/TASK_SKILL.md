# Valve Action State Prediction for V3 EQUAL

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening valve V3 when connected tanks C and D are EQUAL (8, 8)

## Possible Strategies
1. Use valve-comparison-logic to confirm EQUAL state for C and D
2. Apply V3 EQUAL rule from trajectory H13: [+1, 0, 0, 0] (A increases by 1)
3. Clamp levels to zero if negative

## Retrieved Lessons
- From valve-comparison-logic: Must confirm C and D are EQUAL before applying rules
- From state-prediction-tk08-h13: V3 EQUAL increases A by 1 while leaving others unchanged
- From state-prediction-tk08-h02: Results must not be negative (clamp to 0 if needed)

## Execution Checklist
1. Confirm input levels [4, 6, 8, 8] and action V3
2. Validate comparison state is EQUAL for C (8) and D (8)
3. Apply change pattern: A += 1, B unchanged, C unchanged, D unchanged
4. Clamp A to 0 if negative (not needed here)
5. Return final levels [5, 6, 8, 8]

## Cautions
- Only applies to V3 EQUAL case (C=D)
- Does not handle untested V3 states (HIGH, LOW)
- Resulting levels must be clamped to 0 if negative
- Rules are trajectory-specific and may not generalize

Current observations and environment feedback always override this skill.