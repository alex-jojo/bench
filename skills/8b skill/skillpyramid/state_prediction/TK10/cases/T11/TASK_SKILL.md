# Valve Delta Application for V3 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening valve V3 by applying the predefined delta vector for the EQUAL comparison case between tanks C and D.

## Possible Strategies
1. Identify the specified valve (V3) and its connected tanks (C and D).
2. Confirm the comparison case is EQUAL (C = D) based on the initial levels [5, 8, 4, 4].
3. Retrieve the delta vector for V3 and EQUAL comparison case: [0, 0, 0, 0].
4. Apply the delta vector to all four tanks simultaneously with clamping.

## Retrieved Lessons
- **Valve V3 (C and D):** For EQUAL comparison, the delta vector is [0, 0, 0, 0] (no change to any tank). This is derived from state-prediction-tk10-h15's rule for V3 and EQUAL comparison.
- **Delta Vector Application:** All four tanks are updated simultaneously using the delta-vector-application skill, ensuring parallel updates and zero clamping.

## Execution Checklist
- **Valve Identification:** Confirm action is V3.
- **Comparison Case:** Verify C (4) and D (4) are equal.
- **Delta Vector:** Use [0, 0, 0, 0] for V3 and EQUAL.
- **Apply Delta:** Calculate next_state[i] = max(0, before[i] + delta[i]) for all tanks.

## Cautions
- Ensure the comparison case is correctly identified as EQUAL.
- Verify the delta vector is explicitly defined for V3 and EQUAL.
- No partial updates; all deltas are applied at once.
- Tank levels cannot go below zero, but no changes occur here.

Current observations and environment feedback always override this skill.