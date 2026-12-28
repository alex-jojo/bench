# Predict Tanks After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve based on pre-defined delta rules and comparison logic.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3).
2. Determine the comparison case (HIGH, EQUAL, or LOW) between the assigned tanks.
3. Retrieve the delta vector for the valve and comparison case.
4. Apply the delta vector to all four tanks simultaneously, clamping values to zero if negative.

## Retrieved Lessons
- **Valve V1 (A & B):** For comparison case LOW (A < B), delta vector is `[0, -1, -1, 0]` (B and C decrease by 1, others unchanged).
- **Valve V2 (B & C):** For comparison case LOW (B < C), delta vector is `[0, 0, 0, +1]` (D increases by 1).
- **Valve V3 (C & D):** For comparison case LOW (C < D), delta vector is `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).

## Execution Checklist
1. **Identify Valve:** Confirm the specified valve is V1.
2. **Determine Comparison Case:** Compare A and B. Since A=3 < B=6, the comparison is LOW.
3. **Retrieve Delta Vector:** Use the delta vector for V1 and LOW comparison: `[0, -1, -1, 0]`.
4. **Apply Delta:** Update all tanks:
   - A: 3 + 0 = 3
   - B: 6 + (-1) = 5
   - C: 2 + (-1) = 1
   - D: 3 + 0 = 3
5. **Clamp Values:** Ensure all values are non-negative (no clamping needed here).

## Cautions
- Assumes delta rules are consistent across benchmark instances.
- Validates comparison case before delta application.
- Resolves conflicts by prioritizing delta vectors from the most relevant retrieved skills (e.g., h19 for V1 LOW).
- If delta vectors conflict, prioritize the most specific and contextually relevant rule (e.g., h19's delta for V1 LOW).