# Valve Action Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1, V2, or V3) based on the comparison state (LOW, EQUAL, HIGH) of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the comparison state (LOW, EQUAL, HIGH)
3. Apply the predefined four-tank change pattern for the valve and comparison state
4. Clamp any negative levels to 0

## Retrieved Lessons
- **valve-comparison-effect-determination**: Establishes the comparison state determination workflow and clamping rules.
- **state-prediction-tk09-h20**: Shows that V1's EQUAL case is unresolved in observed data, but requires applying predefined rules.
- **state-prediction-tk09-h02**: Demonstrates the need to apply four-tank changes simultaneously and clamp negative values.

## Execution Checklist
1. Confirm the valve being opened (V1) and its assigned tanks (A and B)
2. Verify the comparison state is EQUAL (A = B = 7)
3. Apply the predefined four-tank change pattern for V1 in EQUAL state:
   - Based on trajectory patterns, assume no change when EQUAL (since no data exists for V1 EQUAL, but changes must be applied)
4. Clamp any negative levels to 0 (not needed in this case)
5. Return the updated levels [7, 7, 4, 8]

## Cautions
- No explicit rules exist for V1 in EQUAL state in the provided data
- Assumes no change when EQUAL if no evidence is available
- Requires exact knowledge of valve-specific change rules for other comparison states
- Negative levels must be clamped to 0 even if not explicitly mentioned in the rules

Current observations and environment feedback always override this skill.