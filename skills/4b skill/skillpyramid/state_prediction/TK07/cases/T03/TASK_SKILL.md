# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve, based on comparison cases and fixed delta vectors.

## Possible Strategies
1. **Identify the valve** (e.g., V1, V2, V3) from the action parameter.
2. **Determine the comparison case** by comparing the tanks assigned to the valve:
   - V1: Compare tanks A and B
   - V2: Compare tanks B and C
   - V3: Compare tanks C and D
   - Use HIGH, EQUAL, or LOW based on the comparison.
3. **Retrieve the delta vector** for the valve and comparison case from predefined rules.
4. **Apply the delta vector** to all four tanks [A, B, C, D] simultaneously.
5. **Clamp values to zero** if any tank's level becomes negative.

## Retrieved Lessons
- Delta vectors are inferred from observed trajectories and are fixed per valve and comparison case.
- Comparison cases are determined by the relative values of the assigned tanks before the valve opens.
- All changes occur simultaneously, and negative values are clamped to zero.

## Execution Checklist
1. **Identify the valve** (V1) from the action parameter.
2. **Compare assigned tanks**:
   - For V1: Compare A (7) and B (5) → HIGH.
3. **Retrieve delta vector** for V1 and HIGH (e.g., `[0, -1, +1, 0]` as per inferred rules).
4. **Apply delta to all tanks**:
   - A: 7 + 0 = 7
   - B: 5 + (-1) = 4
   - C: 10 + 1 = 11
   - D: 3 + 0 = 3
5. **Clamp values**:
   - All values are non-negative, so no changes needed.

## Cautions
- Ensure the delta vector matches the valve and comparison case exactly.
- Verify that the comparison is based on the **original before state**, not the updated state.
- If delta vectors are not explicitly provided, use the problem's rule table or inferred patterns from trajectories.
- Always clamp results to zero to prevent negative values.