# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening a specific valve (V1, V2, or V3) using comparison-based rules and zero-boundary constraints

## Possible Strategies
1. Use valve-comparison-logic to determine the comparison state (HIGH/LOW/EQUAL) for the connected tanks
2. Apply valve-specific change rules based on the comparison state
3. Calculate new levels with zero-boundary checks

## Retrieved Lessons
- valve-comparison-logic: Determine comparison state (HIGH/LOW/EQUAL) for connected tanks before valve action
- state-prediction-tk08-h15: Apply valve-specific rules based on comparison state for V1, V2, V3
- state-prediction-tk08-h02: Apply specific rules for V2 and V3 based on observed trajectories

## Execution Checklist
1. Confirm valve action is V2
2. Identify connected tanks B (LEFT) and C (RIGHT)
3. Use valve-comparison-logic to determine comparison state is HIGH (B > C)
4. Apply V2 HIGH rule: Increase B by 1, decrease C by 1
5. Calculate new levels:
   - A: 0 (unchanged)
   - B: 6 + 1 = 7
   - C: 1 - 1 = 0
   - D: 5 (unchanged)
6. Clamp any negative values to 0 (C = 0 is valid)

## Cautions
- Only applies to the specific comparison states documented in the retrieved skills
- Does not handle untested scenarios (e.g., V2 LOW or EQUAL)
- Requires accurate comparison state from valve-comparison-logic
- Changes must be applied simultaneously to all affected tanks

Current observations and environment feedback always override this skill.