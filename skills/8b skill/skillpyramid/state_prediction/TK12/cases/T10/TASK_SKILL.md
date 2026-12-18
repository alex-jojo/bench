# Valve Operation Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks (A-B for V1, B-C for V2, C-D for V3) to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector from the valve's comparison case rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- For V1 (A-B connection): 
  - EQUAL comparison case uses delta vector [-1, 0, 0, 0]
- Delta vectors are applied simultaneously to all four tanks
- Negative values are clamped to zero after calculation

## Execution Checklist
1. Confirm the specified valve is V1
2. Verify the comparison case is EQUAL (A and B levels are equal)
3. Apply delta vector [-1, 0, 0, 0] to all tanks
4. Calculate new levels:
   - A: max(0, 3 + (-1)) = 2
   - B: max(0, 3 + 0) = 3
   - C: max(0, 4 + 0) = 4
   - D: max(0, 3 + 0) = 3
5. Output final levels [2, 3, 4, 3]

## Cautions
- This calculation assumes the delta vector for V1's EQUAL case is [-1, 0, 0, 0]
- All four tanks are updated simultaneously with the same delta vector
- No other valves are active during this operation

Current observations and environment feedback always override this skill.