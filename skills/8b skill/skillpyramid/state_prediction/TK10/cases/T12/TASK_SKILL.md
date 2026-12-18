# Valve Delta Rules and Observations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening valve V3 by applying predefined delta vectors to all four tanks in parallel, using the delta-vector-application skill for consistent delta application.

## Possible Strategies
1. Identify the specified valve (V3) and its connected tanks (C and D).
2. Compare the levels of tanks C and D to determine the comparison case (EQUAL).
3. Retrieve the delta vector for V3's EQUAL case from the rule table: [0, 0, 0, 0].
4. Apply the delta vector to all four tanks simultaneously with clamping: next_state[i] = max(0, before[i] + delta[i]).

## Retrieved Lessons
- **Valve V3 (C & D):** For EQUAL comparison, the delta vector is [0, 0, 0, 0] (no change to any tank).
- **Delta Vector Application:** Ensure all four tanks are updated in parallel, and levels are clamped to zero if negative.

## Execution Checklist
- **Valve Identification:** Confirm the action is V3.
- **Comparison Case:** Verify C and D levels are equal (2 and 2).
- **Delta Vector:** Apply [0, 0, 0, 0] to all tanks.
- **Clamping:** Ensure all levels remain non-negative (no changes needed).

## Cautions
- Ensure correct valve identification and comparison case determination.
- Apply delta vectors to all tanks simultaneously, even if non-connected tanks are unaffected.
- No partial updates; all deltas are applied at once.

Current observations and environment feedback always override this skill.