# Valve State Prediction for V3 Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening valve V3 based on predefined rules for the LOW comparison state (C < D).

## Possible Strategies
1. Identify V3's assigned tanks (C and D)
2. Confirm the comparison state is LOW (C < D)
3. Apply the predefined delta changes for V3's LOW state
4. Clamp any negative values to zero

## Retrieved Lessons
- From `state-prediction-tk09-h16`: When V3 is opened and C < D, D increases by +1 while other tanks remain unchanged
- From `valve-comparison-effect-determination`: Only the specified valve (V3) affects levels, with changes applied simultaneously to all four tanks
- From `state-prediction-tk09-h03`: Note that V3's effect on A and D may indicate data inconsistencies, but current rules prioritize D-only changes for LOW state

## Execution Checklist
1. Verify the valve is V3 and the comparison state is LOW (C < D)
2. Apply the delta changes:
   - A: 0
   - B: 0
   - C: 0
   - D: +1
3. Clamp any negative values to zero (not needed in this case)
4. Return the updated levels [A, B, C, D]

## Cautions
- Only V3's effect rules are applied; other valves are inactive
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to zero
- The rule for V3's LOW state (D +1) is derived from consistent observations in trajectory H16

Current observations and environment feedback always override this skill.