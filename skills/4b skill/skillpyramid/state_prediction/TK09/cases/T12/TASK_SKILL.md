# Valve Effect Prediction (TK09-H10)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 based on the comparison between tanks C and D.

## Possible Strategies
1. Identify the valve's assigned tanks (C and D) and the comparison result (LOW: C < D).
2. Apply the fixed four-tank change for V3 when the comparison is LOW.
3. Clamp any resulting negative values to zero.

## Retrieved Lessons
- **V3's effect for LOW comparison (C < D):** D increases by 1 (confirmed in multiple skills).
- **No changes to tanks outside the valve's assigned pairs** unless explicitly stated in the problem.
- **Clamp negative values to zero** as per the problem's rules.

## Execution Checklist
- **Check comparison result:** C < D (LOW) → D increases by 1.
- **Apply effect to assigned tanks:** C remains unchanged, D increases by 1.
- **Clamp values:** All tanks must be nonnegative.

## Cautions
- Only V3 is activated; other valves have no effect.
- Ensure the comparison logic matches the valve's assigned tanks (C and D).
- If the problem's rules conflict with retrieved skills, prioritize the problem's explicit instructions.

Current observations and environment feedback always override this skill.