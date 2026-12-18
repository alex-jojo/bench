# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, using deterministic delta rules based on the comparison case between its connected tanks.

## Possible Strategies
1. Confirm the specified valve (V1) and its connected tanks (A and B).
2. Compare the levels of the connected tanks to determine the comparison case (LOW, EQUAL, HIGH).
3. Retrieve the pre-defined delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any tank level below zero to zero.

## Retrieved Lessons
- **Valve V1 (A & B):** For a LOW comparison case (A < B), the delta vector is `[0, +1, 0, 0]` (B increases by 1).
- **Clamping Rule:** Ensure no tank level drops below zero after applying deltas.
- **Simultaneous Updates:** All four tanks are updated with the same delta vector, regardless of their connection to the valve.

## Execution Checklist
- **Identify Valve:** Confirm the action is V1.
- **Determine Comparison Case:** Compare A (2) and B (10). Since 2 < 10, the comparison case is LOW.
- **Retrieve Delta Vector:** Use `[0, +1, 0, 0]` for V1 LOW.
- **Apply Deltas:** 
  - A: 2 + 0 = 2
  - B: 10 + 1 = 11
  - C: 0 + 0 = 0
  - D: 8 + 0 = 8
- **Clamp Levels:** All levels are non-negative, so no clamping is needed.

## Cautions
- Assumes the delta vector for V1 LOW is `[0, +1, 0, 0]` as derived from observed examples.
- No evidence exists for V1 EQUAL or HIGH cases, so these are not tested.
- Always verify the comparison case matches the valve's connected tanks (A-B for V1).

Current observations and environment feedback always override this skill.