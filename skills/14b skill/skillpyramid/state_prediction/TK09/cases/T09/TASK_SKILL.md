# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specific valve (V1, V2, or V3) based on comparison logic and predefined change patterns.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the relation (HIGH, EQUAL, LOW)
3. Apply the predefined four-tank change pattern for the valve and comparison state
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-effect-determination** provides the foundational logic for comparing tank levels and applying changes based on the comparison result.
- **state-prediction-tk09-h16** demonstrates that for V3 with C < D (LOW), D increases by +1 while other tanks remain unchanged.
- **state-prediction-tk09-h20** defines specific four-tank changes for V3 when the comparison is HIGH (C > D) as [0, 0, +1, 0], though this may indicate a data inconsistency since V3 affects C and D.

## Execution Checklist
1. Confirm the valve is V3 and the comparison is HIGH (C > D)
2. Apply the predefined change pattern for V3-HIGH (C increases by +1, others unchanged)
3. Clamp any negative tank levels to zero (not needed in this case)
4. Return the updated levels [A, B, C, D]

## Cautions
- The predefined change pattern for V3-HIGH (C > D) may appear counterintuitive but must be followed as per the provided rules.
- Ensure the comparison result (HIGH) matches the actual tank levels before applying changes.
- Verify that no tank level falls below zero after applying changes (clamping is handled implicitly).

Current observations and environment feedback always override this skill.