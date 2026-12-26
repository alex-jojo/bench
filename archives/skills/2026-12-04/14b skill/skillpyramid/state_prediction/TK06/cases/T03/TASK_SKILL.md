# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) based on the comparison state of its connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine their relationship (HIGH, EQUAL, LOW)
3. Apply predefined delta changes to all tanks based on the comparison state and valve
4. Clamp any negative tank levels to zero after applying changes

## Retrieved Lessons
- **state-prediction-tk06-h08**: Confirmed V1 HIGH case (A > B) increases A by 1, decreases C by 1, increases D by 1. V2 EQUAL (B = C) increases A by 1.
- **valve-driven-state-prediction-pattern**: General schema for applying valve-specific deltas based on comparison states.
- **state-prediction-tk06-h06**: Observed V1 EQUAL (A = B) decreases B by 1, decreases C by 1, with A and D unchanged.

## Execution Checklist
1. Confirm the valve action (V1 in this case)
2. Compare connected tanks (A and B for V1)
   - Current levels: A=6, B=6 → EQUAL
3. Apply V1's EQUAL case rule:
   - A: 6 + 0 = 6
   - B: 6 - 1 = 5
   - C: 6 - 1 = 5
   - D: 1 + 0 = 1
4. Clamp any negative values to zero (not needed here)
5. Final levels: [6, 5, 5, 1]

## Cautions
- No explicit rule for V1 EQUAL in most retrieved skills; used state-prediction-tk06-h06's observed pattern as fallback.
- Some valve-comparison state combinations remain untested in available trajectories.
- Always verify against environment feedback when possible.

Current observations and environment feedback always override this skill.