# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve (V1/V2/V3) based on the comparison between its assigned tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve being opened (V1: A/B, V2: B/C, V3: C/D)
2. Compare the two tanks controlled by the valve (HIGH if left > right, EQUAL if equal, LOW if left < right)
3. Apply the valve's predefined rules for the comparison type
4. Update the tanks' levels simultaneously, clamping values to ≥0

## Retrieved Lessons
- **V2 (B, C) with EQUAL comparison**: Both B and C increase by +1 (from state-prediction-tk03-h08)
- **Valve effects are fixed per comparison type** (valve-comparison-level-prediction)
- **Tank levels cannot drop below zero** (valve-comparison-level-prediction)

## Execution Checklist
1. Confirm valve is V2 (B and C)
2. Verify comparison is EQUAL (B=6, C=6)
3. Apply V2 EQUAL rule: B += 1, C += 1
4. Update levels: A=1, B=7, C=7, D=8
5. Clamp values to ≥0 (no changes needed)

## Cautions
- Assumes fixed valve rules for comparison types
- Requires accurate comparison state interpretation
- Conflicting rules between retrieved skills may require further validation
- Current observations override skill recommendations

Current observations and environment feedback always override this skill.