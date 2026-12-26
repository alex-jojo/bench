# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on initial levels and comparison state (LOW, EQUAL, HIGH)

## Possible Strategies
1. Identify valve connections (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine state (LOW, EQUAL, HIGH)
3. Apply predefined delta changes based on valve and state
4. Clamp negative values to 0

## Retrieved Lessons
- valve-comparison-effect-determination: Provides general framework for comparing tanks and applying delta changes based on comparison state
- state-prediction-tk09-h13: Demonstrates V2 behavior when B > C (HIGH) - B+1, C-1, D+1
- state-prediction-tk09-h03: Notes that V2's EQUAL state has no observed data but suggests potential for no change

## Execution Checklist
1. Confirm valve assignment (V2 connects B and C)
2. Validate comparison state (B = C → EQUAL)
3. Apply delta changes for V2 in EQUAL state:
   - No changes to B, C, or other tanks (based on lack of observed data for EQUAL state)
4. Clamp any negative values to 0 (not needed in this case)
5. Return updated levels [A, B, C, D]

## Cautions
- No explicit rules provided for V2 in EQUAL state in retrieved skills
- Assumed no change for EQUAL state due to lack of observed data
- Actual rules may differ if additional data becomes available
- Negative values are clamped to 0 even if not explicitly needed

Current observations and environment feedback always override this skill.