# Valve State Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1/V2/V3) based on comparison state (LOW/EQUAL/HIGH) and predefined delta patterns.

## Possible Strategies
1. Identify valve's assigned tanks (V2: B-C)
2. Compare levels to determine state (HIGH: B > C)
3. Apply predefined delta pattern for V2-HIGH
4. Clamp negative values to zero
5. Return updated [A,B,C,D] levels

## Retrieved Lessons
- valve-comparison-effect-determination: Provides comparison-based delta application framework
- state-prediction-tk09-h09: Confirms V2-HIGH pattern (B+1, C-1, D+1)
- state-prediction-tk09-h13: Validates V2-HIGH pattern (B+1, C-1, D+1)

## Execution Checklist
1. Confirm valve V2 connects tanks B and C
2. Verify comparison state is HIGH (B=8 > C=0)
3. Apply delta pattern:
   - B = 8 + 1 = 9
   - C = 0 - 1 = 0 (clamped from -1)
   - D = 9 + 1 = 10
   - A remains unchanged at 8
4. Ensure no tank levels are negative after clamping

## Cautions
- Only apply deltas to all four tanks simultaneously
- Always clamp negative values to zero
- Delta patterns may vary by valve type and comparison state
- Verify comparison state matches exact valve connections

Current observations and environment feedback always override this skill.