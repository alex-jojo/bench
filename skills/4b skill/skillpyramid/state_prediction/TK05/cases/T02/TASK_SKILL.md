# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) based on the comparison between the valve's associated tanks. Apply fixed delta vectors derived from the comparison case.

## Possible Strategies
1. **Identify the valve** (V1: A/B, V2: B/C, V3: C/D) from the action input.
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's two associated tanks.
3. **Retrieve the delta vector** for the valve and comparison case from the benchmark's rule table.
4. **Apply the delta vector** to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **V2 (B/C) EQUAL**: Delta vector `[0, +1, 0, 0]` (confirmed in `state-prediction-tk05-h02`).
- **Valve constraints**: Only the specified valve's tanks are modified; other tanks remain unchanged.
- **Clamping**: Use `max(0, before[i] + delta[i])` to ensure non-negative levels.

## Execution Checklist
- **Step 1**: Confirm the active valve (V2 in this case).
- **Step 2**: Compare B and C tanks: `B=4`, `C=4` → **EQUAL**.
- **Step 3**: Retrieve delta vector for V2 and EQUAL: `[0, +1, 0, 0]`.
- **Step 4**: Apply delta to all tanks:
  - A: `3 + 0 = 3`
  - B: `4 + 1 = 5`
  - C: `4 + 0 = 4`
  - D: `8 + 0 = 8`
- **Step 5**: Clamp all values to zero (none required here).

## Cautions
- **Delta consistency**: Ensure the delta vector aligns with the valve's assigned tanks (e.g., V2 affects only B and C).
- **Unresolved cases**: If the delta vector is unclear (e.g., missing rules), use the benchmark's trajectory data or lower-level skills for inference.
- **Environment feedback**: Always override the skill with current observations if they contradict the delta vector.

Current observations and environment feedback always override this skill.