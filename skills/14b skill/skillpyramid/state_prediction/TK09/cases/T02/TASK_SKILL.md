# Valve State Prediction for TK09 (V3 EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening valve V3 when tanks C and D are EQUAL (both level 1 in this case).

## Possible Strategies
1. Identify V3's assigned tanks (C and D)
2. Confirm comparison state is EQUAL (C = D)
3. Apply predefined delta changes from trajectory H20: [-1, -1, +1, 0]
4. Clamp any negative values to 0

## Retrieved Lessons
- From "valve-comparison-effect-determination": Core logic for comparing tanks and applying deltas
- From "state-prediction-tk09-h20": Confirmed that for V3 EQUAL, the change pattern is [-1, -1, +1, 0]
- From "state-prediction-tk09-h02": Validation that comparison state determines which delta pattern to apply

## Execution Checklist
1. Verify valve is V3 and assigned tanks are C and D
2. Confirm comparison state is EQUAL (C = D = 1)
3. Apply delta changes:
   - A: 5 - 1 = 4
   - B: 2 - 1 = 1
   - C: 1 + 1 = 2
   - D: 1 + 0 = 1
4. Clamp all values to ≥0 (all values are already ≥0)
5. Return final levels [4, 1, 2, 1]

## Cautions
- This solution assumes the delta pattern from trajectory H20 applies to this instance
- No observed data exists for V3 EQUAL in other trajectories
- If environment feedback contradicts this prediction, re-evaluate using comparison logic

Current observations and environment feedback always override this skill.