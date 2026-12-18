# Predict Tank Levels After Opening Valve V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening valve V1 with an EQUAL comparison case, applying fixed delta vectors to all tanks simultaneously.

## Possible Strategies
1. Identify valve V1 and its connected tanks A and B.
2. Confirm the comparison case is EQUAL (A = B).
3. Retrieve the delta vector for V1 in EQUAL case from rules.
4. Apply the delta vector to all four tanks [A, B, C, D] simultaneously.
5. Clamp all values to ≥0 after applying deltas.

## Retrieved Lessons
- **Valve V1 EQUAL Case Delta**: From `state-prediction-tk02-h04`, the delta for V1 in EQUAL case is `[0, 0, 0, 0]` (no change). This matches symmetry assumptions for unobserved cases.
- **Delta Application**: All four tanks receive the full delta vector simultaneously, even if non-connected tanks are not logically affected.

## Execution Checklist
- **Valve Identification**: Confirm action is V1 (connected to A and B).
- **Comparison Case**: Verify A and B are equal (6 == 6).
- **Delta Vector**: Use `[0, 0, 0, 0]` for V1 in EQUAL case.
- **Apply Deltas**: Compute next_state[i] = max(0, before[i] + delta[i]) for all tanks.
- **Clamp Values**: Ensure no tank level drops below zero (already satisfied in this case).

## Cautions
- Assumes delta vectors are defined for all comparison cases; no explicit delta provided for EQUAL case in retrieved skills.
- Deltas are fixed and do not vary with tank values.
- Non-connected tanks (C and D) receive the full delta vector even if not directly affected by V1.

Current observations and environment feedback always override this skill.