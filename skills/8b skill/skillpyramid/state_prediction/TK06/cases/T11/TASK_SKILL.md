# Valve Action Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) by determining the comparison case between connected tanks and applying standardized delta vectors.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Apply the predefined delta vector for the valve and comparison case to all four tanks simultaneously.
4. Clamp any negative values to zero.

## Retrieved Lessons
- **Valve V3 (C ↔ D)**: 
  - **HIGH (C > D)**: Delta vector is [0, +1, -1, +1] (based on example trajectory H15).
  - **LOW (C < D)**: Delta vector is [0, +1, 0, -1] (from skill state-prediction-tk06-h01).
  - **EQUAL (C = D)**: No data provided; assume undefined.

## Execution Checklist
1. **Identify Valve**: Confirm action is V3.
2. **Determine Comparison Case**:
   - Compare C (8) and D (4). Since 8 > 4, comparison case is HIGH.
3. **Apply Delta Vector**:
   - Use delta [0, +1, -1, +1] for V3 HIGH.
   - Calculate new levels:
     - A: 5 + 0 = 5
     - B: 1 + 1 = 2
     - C: 8 - 1 = 7
     - D: 4 + 1 = 5
4. **Clamp Values**: All values are non-negative, no clamping needed.

## Cautions
- Assumes delta vectors are predefined and correctly applied.
- No data exists for EQUAL cases for V3; avoid using this case.
- Verify delta vector matches expected rules for the valve and comparison case.

Current observations and environment feedback always override this skill.