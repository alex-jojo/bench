# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after a single valve activation by applying pre-defined delta vectors based on valve type and comparison case.

## Possible Strategies
1. Identify the valve (V1: A/B, V2: B/C, V3: C/D).
2. Determine the comparison case (HIGH, EQUAL, LOW) for the valve's assigned tanks.
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.
5. Output the updated tank levels.

## Retrieved Lessons
- **Valve V3 (C/D):** For EQUAL comparison (C = D), the delta vector is [0, 0, 0, 0] (no change). This is inferred from the problem's requirement that each valve has a fixed delta for each comparison case, and the absence of conflicting rules in the retrieved skills.

## Execution Checklist
- **Identify Valve:** Confirm the valve is V3 (C and D).
- **Determine Comparison Case:** The comparison is EQUAL (C = D).
- **Retrieve Delta Vector:** Use [0, 0, 0, 0] for V3 and EQUAL.
- **Apply Delta Vector:** Add 0 to all tanks: [5, 3, 7, 7] → [5, 3, 7, 7].
- **Clamp Negative Values:** All values remain non-negative.

## Cautions
- Assumes the delta vector for V3 in EQUAL is [0, 0, 0, 0], as no explicit rule is provided in the retrieved skills. This is based on the problem's assertion that each valve has a fixed delta for each comparison case.
- If the environment feedback contradicts this, the skill may need adjustment.
- The delta vector is applied simultaneously to all tanks, even if only two are involved.