# Valve Delta Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, D after opening a specified valve with a given comparison case using pre-defined delta rules.

## Possible Strategies
1. Identify the specified valve (V2 in this case) and its connected tanks (B and C).
2. Compare the levels of the connected tanks (B=4, C=1) to determine the comparison case (HIGH, EQUAL, or LOW).
3. Retrieve the predefined delta vector for the valve and comparison case (V2-HIGH: [0, 0, -1, 0]).
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve V2 (B & C) HIGH case:** Delta = [0, 0, -1, 0] (from state-prediction-tk07-h11 and state-prediction-tk07-h16).
- **Comparison Case Determination:** B (4) > C (1) → HIGH (from state-prediction-tk07-h12).
- **Delta Application:** Apply changes simultaneously to all tanks and clamp to zero (from state-prediction-tk07-h14).

## Execution Checklist
- **Validate Valve:** Confirm action is V2.
- **Compare Tanks:** B (4) > C (1) → HIGH.
- **Retrieve Delta:** Use [0, 0, -1, 0] for V2-HIGH.
- **Apply Delta:** 
  - A: 6 + 0 = 6
  - B: 4 + 0 = 4
  - C: 1 + (-1) = 0
  - D: 5 + 0 = 5
- **Clamp Values:** Ensure all values are non-negative (0 is valid).

## Cautions
- Assumes pre-defined delta rules exist for V2-HIGH.
- Requires correct initial comparison evaluation (B > C).
- No evidence for unresolved cases (e.g., V2-EQUAL/LOW).

Current observations and environment feedback always override this skill.