# Valve Action Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on the comparison state of its connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine their relationship (HIGH, EQUAL, LOW)
3. Apply predefined delta changes to all tanks based on the comparison state and valve
4. Clamp any negative tank levels to zero after applying changes

## Retrieved Lessons
- **state-prediction-tk06-h08** provides V1's HIGH and EQUAL rules: 
  - V1 HIGH (A > B): A+1, C-1, D+1
  - V1 EQUAL (A = B): A+1
- **state-prediction-tk06-h19** indicates V1 LOW (A < B) decreases A by 1
- **valve-driven-state-prediction-pattern** confirms changes apply to all tanks simultaneously, with negative clamping

## Execution Checklist
1. **Identify valve and comparison state**:
   - Valve: V1 (A-B), given in task
   - Comparison: LOW (A < B), given in task

2. **Apply V1's LOW rule**:
   - Based on **state-prediction-tk06-h19**, V1 LOW (A < B) decreases A by 1
   - No explicit rules for other tanks in V1 LOW, but **valve-driven-state-prediction-pattern** indicates changes to all tanks
   - Infer symmetric pattern from V1 HIGH (A+1, C-1, D+1) → V1 LOW (A-1, C+1, D-1)

3. **Calculate new levels**:
   - A: 6 - 1 = 5
   - B: 7 (unchanged)
   - C: 3 + 1 = 4
   - D: 1 - 1 = 0 (clamped to 0)

4. **Validate constraints**:
   - All changes apply simultaneously
   - No negative levels (D=0 is valid)

## Cautions
- V1 LOW rules are inferred from patterns, not explicitly tested in retrieved skills
- Ensure negative levels are clamped to zero
- Avoid assumptions for untested valve-comparison state combinations

Current observations and environment feedback always override this skill.