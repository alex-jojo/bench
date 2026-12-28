# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on the comparison between the valve's associated tanks. Apply fixed delta vectors derived from the comparison case.

## Possible Strategies
1. **Identify the valve** (V1: A/B, V2: B/C, V3: C/D).
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's associated tanks.
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values to zero**.

## Retrieved Lessons
- **Valve V3 (C/D) with LOW comparison** (C < D): Delta vector is `[0, 0, +1, +1]` (from state-prediction-tk05-h02).
- **Valve V3 (C/D) with HIGH comparison** (C > D): Delta vector is `[-1, 0, 0, -1]` (from state-prediction-tk05-h18).
- **Valve V3 (C/D) with EQUAL comparison** (C = D): Delta vector is `[0, 0, 0, +1]` (from state-prediction-tk05-h16).

## Execution Checklist
1. **Confirm the active valve** is V3.
2. **Compare tanks C and D** in the before state: C = 6, D = 7 → C < D → comparison is **LOW**.
3. **Retrieve delta vector** for V3 and LOW: `[0, 0, +1, +1]`.
4. **Apply delta vector** to all tanks:
   - A: 2 + 0 = 2
   - B: 0 + 0 = 0
   - C: 6 + 1 = 7
   - D: 7 + 1 = 8
5. **Clamp negative values** (none in this case).

## Cautions
- Only the specified valve's tanks (C and D) are affected. Other tanks (A and B) should not be modified.
- Delta vectors are fixed for each valve and comparison case. Conflicting rules in retrieved skills may indicate incomplete or inconsistent data.
- Always verify that the delta vector aligns with the problem's constraints (only the valve's tanks are modified).

Current observations and environment feedback always override this skill.