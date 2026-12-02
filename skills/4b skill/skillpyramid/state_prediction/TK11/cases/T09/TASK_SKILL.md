# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the assigned tanks to determine the comparison result (HIGH, EQUAL, or LOW).
3. Apply the valve's fixed effect based on the comparison result using verified rules from retrieved skills.
4. Adjust the levels of the assigned tanks simultaneously and clamp any resulting level below zero to zero.

## Retrieved Lessons
- **Valve V3 (C and D):** When the comparison is **LOW** (C < D), the effect is to **increase C by 1** and **leave D unchanged** (confirmed in state-prediction-tk11-h09).
- **General Rule:** For any valve, the effect is determined by the comparison between its assigned tanks, with changes applied simultaneously to all affected tanks.

## Execution Checklist
1. **Identify Valve and Tanks:** Confirm the valve (V3) and its assigned tanks (C and D).
2. **Compare Tanks:** Check if C < D (LOW). In this case, C=1, D=9 → LOW.
3. **Apply Effect:** Increase C by 1 (1 → 2), D remains 9.
4. **Adjust Other Tanks:** A and B remain unchanged.
5. **Clamp Values:** Ensure all levels are nonnegative (no changes needed here).

## Cautions
- Ensure the comparison is between the correct tanks for the valve.
- Verify that changes are applied only to the assigned tanks.
- If the comparison result is not explicitly covered by retrieved rules, use the most relevant skill (e.g., valve-effects-comparison-pattern) to infer the effect.
- Current observations and environment feedback always override this skill.