# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve with a given comparison case, applying fixed delta vectors based on valve rules.

## Possible Strategies
1. Identify the valve (V3) and its connected tanks (C and D)
2. Confirm the comparison case (LOW) based on current levels (C=3 < D=8)
3. Apply the delta vector for V3 LOW case: [-1, 0, -1, +1] (from state-prediction-tk01-h13)
4. Clamp all values to non-negative integers

## Retrieved Lessons
- Valve V3's LOW case delta vector is [-1, 0, -1, +1] (from state-prediction-tk01-h13)
- All four tanks are updated simultaneously with the same delta vector
- Negative values are clamped to zero

## Execution Checklist
- Confirm valve identity: V3
- Verify comparison case: C (3) < D (8) → LOW
- Apply delta vector: [-1, 0, -1, +1]
- Calculate new levels:
  - A: max(0, 6 + (-1)) = 5
  - B: max(0, 4 + 0) = 4
  - C: max(0, 3 + (-1)) = 2
  - D: max(0, 8 + 1) = 9

## Cautions
- Ensure comparison is evaluated before applying delta
- All tank updates must occur simultaneously
- Clamping to zero is mandatory for negative results
- This solution assumes the delta vector from state-prediction-tk01-h13 is valid for the given comparison case

Current observations and environment feedback always override this skill.