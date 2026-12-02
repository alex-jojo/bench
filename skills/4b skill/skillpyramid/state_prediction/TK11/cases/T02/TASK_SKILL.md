# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve (V1, V2, or V3) based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve to open and its assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the assigned tanks (HIGH, EQUAL, or LOW).
3. Apply the fixed effect for the comparison (e.g., A increases by 1, B decreases by 1 for V1 with LOW).
4. Clamp any resulting tank level below zero to zero.

## Retrieved Lessons
- **Valve V1 (A-B):** When the comparison is LOW (A < B), A increases by 1 and B decreases by 1 (confirmed by multiple trajectories).
- **Valve V2 (B-C):** When the comparison is HIGH (B > C), C increases by 1 (supported by trajectory H15).
- **Valve V3 (C-D):** When the comparison is HIGH (C > D), D increases by 1 (supported by trajectory H15).

## Execution Checklist
- **Check the valve assignment:** V1 affects A and B.
- **Compare the assigned tanks:** A=2, B=5 → LOW (A < B).
- **Apply the effect for LOW:** A increases by 1 (2 → 3), B decreases by 1 (5 → 4).
- **Clamp negative values:** All tanks remain non-negative.
- **Final levels:** [3, 4, 9, 3].

## Cautions
- Ensure the comparison is between the correct tanks for the valve.
- Verify the effect is applied only to the valve's assigned tanks.
- Clamp negative values to zero.
- Resolve conflicts between retrieved skills by prioritizing general rules (e.g., valve-effects-comparison-pattern) over specific trajectories.
- If the comparison result is unclear, recheck the tank levels before applying the effect.