# Valve Action Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on the comparison state (HIGH, EQUAL, LOW) between the valve's connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the connected tanks to determine the state (HIGH, EQUAL, LOW).
3. Apply the pre-defined change pattern for that valve-state combination.
4. Clamp any negative levels to zero.

## Retrieved Lessons
- **valve-action-comparison-based**: Establishes that valve effects depend on the comparison state of its connected tanks.
- **state-prediction-tk05-h02**: For V3 LOW (C < D), C and D increase by 1.
- **state-prediction-tk05-h20**: For V3 LOW (C < D), B decreases by 1, C increases by 1, D increases by 1 (but B is clamped to zero if negative).
- **state-prediction-tk05-h19**: For V3 LOW (C < D), C and D increase by 1.

## Execution Checklist
1. **Identify Valve and Tanks**: V3 connects C and D.
2. **Compare Tanks**: C = 6, D = 7 → LOW (C < D).
3. **Apply Changes**:
   - Based on **state-prediction-tk05-h02**: C increases by 1 (6→7), D increases by 1 (7→8).
   - Based on **state-prediction-tk05-h20**: B decreases by 1 (0→0, clamped), C increases by 1 (6→7), D increases by 1 (7→8).
   - Based on **state-prediction-tk05-h19**: C increases by 1 (6→7), D increases by 1 (7→8).
4. **Clamp Levels**: No negative values in this case.
5. **Final Levels**: [A=2, B=0, C=7, D=8].

## Cautions
- Conflicting rules exist for V3 LOW (e.g., whether B changes). Prioritize rules from the most relevant trajectory (e.g., h02 or h19).
- Always clamp levels to zero if negative.
- This skill assumes fixed patterns; deviations in the environment may require re-evaluation.

Current observations and environment feedback always override this skill.