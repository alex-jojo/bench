# Valve Delta Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to all four tanks simultaneously when a valve is opened, based on the comparison case (HIGH, EQUAL, LOW) between its connected tanks. This skill abstracts the common pattern across all lower-level valve rule implementations.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Determine comparison_case from the original before state
3. Retrieve delta vector for valve and comparison_case from validated rules
4. Apply delta to all four tanks with zero-clamping

## Retrieved Lessons
- **Valve V1 (A-B):** For LOW (A < B), delta is [-1, +1, 0, 0] (A decreases by 1, B increases by 1)
- **Valve V2 (B-C):** For LOW (B < C), delta is [0, -1, +1, 0] (B decreases by 1, C increases by 1)
- **Valve V3 (C-D):** For LOW (C < D), delta is [0, 0, -1, +1] (C decreases by 1, D increases by 1)
- All deltas are applied simultaneously to all four tanks
- Clamping to zero is mandatory for any negative result

## Execution Checklist
1. **Identify Valve:** Confirm action is V1 (A-B comparison)
2. **Determine Comparison:** Compare A (3) and B (7) → LOW (A < B)
3. **Retrieve Delta:** Use [-1, +1, 0, 0] for V1-LOW
4. **Apply Delta:**
   - A: max(0, 3 + (-1)) = 2
   - B: max(0, 7 + 1) = 8
   - C: max(0, 6 + 0) = 6
   - D: max(0, 4 + 0) = 4

## Cautions
- Ensure comparison_case is evaluated before any delta application
- All tank updates must be simultaneous
- This skill assumes delta vectors from validated rules; untested cases may require additional data
- The delta vector for V1-LOW is explicitly validated in state-prediction-tk01-h02

Current observations and environment feedback always override this skill.