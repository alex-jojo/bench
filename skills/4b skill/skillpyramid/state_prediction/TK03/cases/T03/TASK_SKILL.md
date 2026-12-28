# Valve Delta Apply Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparison rules between connected tanks.

## Possible Strategies
1. Identify the active valve (V1, V2, or V3).
2. Compare the assigned tanks to determine the comparison case (LOW, EQUAL, HIGH).
3. Retrieve the delta vector for the valve and comparison case from the rules.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.
5. Output the resulting tank levels.

## Retrieved Lessons
- **Valve V1 (A-B):** When comparison is LOW (A < B), delta is [0, +1, 0, -1]. For EQUAL (A = B), no explicit rule exists in retrieved skills, so default to [0, 0, 0, 0].
- **Valve V2 (B-C):** For EQUAL (B = C), delta is [-1, 0, -1, 0].
- **Valve V3 (C-D):** For EQUAL (C = D), delta is [0, 0, -1, 0].

## Execution Checklist
1. **Identify Valve:** Confirm the specified valve is V1.
2. **Determine Comparison Case:** For V1, compare A (9) and B (9) → EQUAL.
3. **Retrieve Delta Vector:** For V1 and EQUAL, use [0, 0, 0, 0] (no rule found in retrieved skills).
4. **Apply Delta:** Update all tanks: [9+0, 9+0, 9+0, 6+0] → [9, 9, 9, 6].
5. **Clamp Values:** All values are non-negative, so no changes needed.

## Cautions
- Assumes rules are consistent across instances; may need adjustment if rule patterns change.
- If no rule exists for a comparison case, default to [0, 0, 0, 0].
- Current observations and environment feedback always override this skill.