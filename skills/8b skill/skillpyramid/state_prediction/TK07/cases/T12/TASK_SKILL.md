# Valve Delta Application for Tank Levels

This skill predicts the resulting water levels in four tanks after opening a specified valve, applying delta rules based on comparison cases between connected tanks.

## Purpose
Apply predefined delta vectors to tank levels based on the comparison case of the specified valve, ensuring simultaneous updates to all tanks and zero-flooring for negative values.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Confirm the valve (V3) and compare its connected tanks (C and D). Since both are 7, the comparison is EQUAL.
2. **Retrieve Delta Vector**: Use the delta vector for V3's EQUAL case, which is [0, +1, +1, 0] (from state-prediction-tk07-h11).
3. **Apply Delta Simultaneously**: Update all four tanks using the delta vector and clamp values to zero if necessary.

## Retrieved Lessons
- **Valve Delta Rules**: V3's EQUAL case uses [0, +1, +1, 0] (state-prediction-tk07-h11).
- **Simultaneous Updates**: All four tanks are updated at once (state-prediction-tk07-h15).
- **Zero-Flooring**: Negative values are set to zero (state-prediction-tk07-h14).

## Execution Checklist
- **Confirm Valve**: Action is V3 (C-D).
- **Compare Tanks**: C = 7, D = 7 → EQUAL.
- **Apply Delta**: 
  - A: 9 + 0 = 9
  - B: 5 + 1 = 6
  - C: 7 + 1 = 8
  - D: 7 + 0 = 7
- **Validate**: All values are non-negative; no clamping needed.

## Cautions
- Ensure delta vectors are applied to all four tanks simultaneously.
- Verify comparison cases match the valve's connected tanks (C-D for V3).
- No partial or delayed application of deltas.

Current observations and environment feedback always override this skill.