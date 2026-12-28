# Valve Delta Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case between its assigned tanks.

## Possible Strategies
1. **Identify the valve** (V1, V2, or V3) from the action input.
2. **Determine the comparison case** (LOW, EQUAL, or HIGH) between the valve's assigned tanks.
3. **Retrieve the delta vector** for the valve and comparison case from environment-specific rules.
4. **Apply the delta** to all four tanks simultaneously, clamping negative values to zero.
5. **Output the resulting levels**.

## Retrieved Lessons
- **Valve V1 (A-B):** For **LOW (A < B)** comparison, the delta vector is `[0, +1, 0, -1]` (from state-prediction-tk03-h17 and state-prediction-tk03-h15).
- **Delta application:** Changes apply to all four tanks simultaneously, even if only two are directly involved (e.g., V1 affects A, B, C, D).
- **Clamping:** Negative values are set to zero, as specified in the problem statement.

## Execution Checklist
1. **Identify the valve** (e.g., V1) from the action input.
2. **Compare the assigned tanks** (e.g., A and B for V1) to determine the comparison case (LOW, EQUAL, or HIGH).
3. **Retrieve the delta vector** for the valve and comparison case:
   - For **V1 (A-B) with LOW**, use `[0, +1, 0, -1]`.
4. **Apply the delta** to all four tanks:
   - A: `before[A] + delta[0]`
   - B: `before[B] + delta[1]`
   - C: `before[C] + delta[2]`
   - D: `before[D] + delta[3]`
5. **Clamp negative values** to zero:
   - `next_state[i] = max(0, before[i] + delta[i])`.

## Cautions
- Delta vectors are environment-specific and may vary between cases. Always verify against the provided rules.
- The comparison case must be correctly determined between the valve's assigned tanks (e.g., A-B for V1).
- Inconsistent rules (e.g., conflicting deltas for V1 LOW) may exist in some trajectories, but this skill uses the most consistent rule from the provided data.
- This skill assumes the delta vector applies to all tanks, even if only two are directly involved (as observed in the trajectory).

Current observations and environment feedback always override this skill.