# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels of four tanks after opening a specified valve, using comparison cases and predefined delta rules.

## Possible Strategies
1. Identify the specified valve (V3) and its connected tanks (C and D).
2. Determine the comparison case (EQUAL) between C and D.
3. Retrieve the delta vector for V3's EQUAL case from the rules table.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve Delta Rules (state-prediction-tk07-h11):** For V3's EQUAL case, the delta vector is [0, +1, +1, 0].
- **Delta Application (state-prediction-tk07-h16):** Ensure deltas are applied simultaneously to all tanks.
- **Zero Clamping (state-prediction-tk07-h04):** If any tank's level drops below zero, set it to zero.

## Execution Checklist
1. **Identify Valve:** Confirm action is V3.
2. **Determine Comparison Case:** Compare C (8) and D (8) → EQUAL.
3. **Retrieve Delta Vector:** Use [0, +1, +1, 0] for V3-EQUAL.
4. **Apply Delta:** 
   - A: 8 + 0 = 8
   - B: 7 + 1 = 8
   - C: 8 + 1 = 9
   - D: 8 + 0 = 8
5. **Clamp Values:** All values are non-negative; no changes needed.

## Cautions
- Assumes delta rules are correctly defined for V3-EQUAL.
- Ensures simultaneous application of deltas to all tanks.
- Handles zero clamping as required by the problem constraints.

Current observations and environment feedback always override this skill.