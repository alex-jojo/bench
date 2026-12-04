# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison states (HIGH/LOW/EQUAL) and fixed adjustment patterns.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks' levels to determine the state (HIGH/LOW/EQUAL)
3. Apply valve-specific adjustment patterns based on the comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Core logic for comparing connected tanks and mapping to adjustment patterns
- **state-prediction-tk04-h18**: V3 LOW adjustment pattern (+1 A, +1 C, -1 D)
- **state-prediction-tk04-h04**: V3 affects C and D with level adjustments based on comparison

## Execution Checklist
1. Confirm valve is V3 and connected tanks are C (2) and D (3)
2. Verify comparison state is LOW (C < D)
3. Apply adjustment pattern from h18 for V3 LOW:
   - A: 8 + 1 = 9
   - B: 2 (unchanged)
   - C: 2 + 1 = 3
   - D: 3 - 1 = 2
4. Clamp any negative levels to 0 (not needed here)
5. Return final levels [9, 2, 3, 2]

## Cautions
- Adjustment patterns are fixed per valve/comparison pair but not explicitly documented; requires inference from prior examples
- Only the specified valve (V3) is active; other valves remain closed
- Negative levels are clamped to 0 as per original observations

Current observations and environment feedback always override this skill.