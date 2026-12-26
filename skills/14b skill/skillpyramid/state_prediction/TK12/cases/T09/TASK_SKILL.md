# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison state (HIGH, EQUAL, LOW) between the connected tanks.
3. Retrieve the predefined delta vector for the valve and comparison state.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-action-rule-application**: Apply delta vectors based on valve-comparison-case pairs, ensuring simultaneous updates and non-negative levels.
- **valve-action-comparison-based-prediction**: Use comparison states (HIGH, EQUAL, LOW) to select the correct delta vector for the valve.
- **state-prediction-tk12-h15**: Observed that V2 (B-C) with LOW (B < C) applies delta `[0, 0, +1, 0]`. For HIGH (B > C), assume the inverse delta `[0, 0, -1, +1]` based on symmetry.

## Execution Checklist
1. **Identify Valve and Tanks**:
   - V2 connects B and C.
2. **Determine Comparison Case**:
   - B = 9, C = 3 → B > C → HIGH.
3. **Retrieve Delta Vector**:
   - From retrieved skills, V2-HIGH is inferred as `[0, 0, -1, +1]` (inverse of V2-LOW).
4. **Apply Delta Vector**:
   - A: 8 + 0 = 8
   - B: 9 + 0 = 9
   - C: 3 - 1 = 2
   - D: 4 + 1 = 5
5. **Clamp Negative Values**:
   - All values are non-negative.

## Cautions
- **Unobserved Cases**: V2-HIGH is inferred from symmetry but not explicitly tested in retrieved skills. Verify with actual rule tables if available.
- **Delta Assumptions**: The delta for V2-HIGH is an educated guess based on V2-LOW. Rule tables should be consulted for accuracy.
- **Zero Clamping**: Always ensure no tank level falls below zero after applying the delta.

Current observations and environment feedback always override this skill.