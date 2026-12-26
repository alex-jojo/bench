# Valve State Prediction for V3 HIGH Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening valve V3 when the comparison between tanks C and D is HIGH (C > D).

## Possible Strategies
1. Identify V3's assigned tanks (C and D)
2. Confirm HIGH comparison state (C > D)
3. Apply predefined delta rule for V3 HIGH from trajectory H20
4. Clamp results to non-negative values if needed

## Retrieved Lessons
- From `valve-comparison-effect-determination`: 
  - Use HIGH/EQUAL/LOW comparison logic for valve operations
  - Apply simultaneous delta changes to all four tanks
  - Clamp negative values to zero
- From `state-prediction-tk09-h20`: 
  - V3 HIGH (C > D) applies [0, 0, +1, 0] delta
  - This rule was validated in multiple observed steps

## Execution Checklist
1. Verify valve action is V3
2. Confirm comparison state is HIGH (C=7 > D=2)
3. Apply delta [0, 0, +1, 0] to all tanks:
   - A: 8 + 0 = 8
   - B: 7 + 0 = 7
   - C: 7 + 1 = 8
   - D: 2 + 0 = 2
4. Clamp any negative values to 0 (not needed here)
5. Return final levels [8, 7, 8, 2]

## Cautions
- Only applicable for V3 HIGH comparison state
- Assumes predefined delta rules are accurate for this case
- Does not account for untested scenarios or conflicting rules
- Requires precise knowledge of tank assignments (V3 = C-D)

Current observations and environment feedback always override this skill.