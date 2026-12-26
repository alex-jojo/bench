# Valve Effect Prediction for TK08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specific valve (V1, V2, or V3) based on comparison states (HIGH/LOW/EQUAL) between connected tanks

## Possible Strategies
1. Use valve-comparison-logic to determine the comparison state of connected tanks
2. Apply valve-specific rules based on the comparison state
3. Clamp negative levels to zero

## Retrieved Lessons
- **valve-comparison-logic**: Determines comparison state (HIGH/LOW/EQUAL) between connected tanks before valve action
- **state-prediction-tk08-h15**: Applies changes to tanks based on comparison state and valve type
- **state-prediction-tk08-h03**: Shows that V3's LOW case decreases A and C while increasing D

## Execution Checklist
1. Confirm the valve to be opened (V3 in this case)
2. Identify connected tanks (C and D for V3)
3. Use valve-comparison-logic to determine comparison state (HIGH for C > D)
4. Apply changes based on V3's HIGH case rules (not explicitly defined in retrieved skills, but inferred from patterns)
   - Decrease C by 1
   - Increase D by 1
   - Decrease A by 1 (based on V3 LOW case pattern)
5. Clamp any negative levels to zero
6. Return final levels [A, B, C, D]

## Cautions
- Valve-specific change rules for untested cases (like V3 HIGH) are inferred from patterns and may not be accurate
- Always verify that changes are applied to all affected tanks simultaneously
- If negative levels are predicted, clamp them to zero

Current observations and environment feedback always override this skill.