# Valve Delta Prediction for V1 Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening valve V1 using comparison-based delta rules for EQUAL cases between connected tanks.

## Possible Strategies
1. Identify V1's connected tanks (A-B)
2. Confirm EQUAL comparison (9 == 9)
3. Apply delta vector [-1, +1, 0, 0] from valve-delta-rules
4. Update all four tanks simultaneously
5. Enforce non-negative levels

## Retrieved Lessons
- Use standardized delta vectors from valve-delta-rules for V1/EQUAL: [-1, +1, 0, 0]
- Apply delta to all four tanks even if unrelated to the valve
- Clamp values to zero for negative results

## Execution Checklist
1. Confirm valve is V1 (action space validation)
2. Verify A and B levels are equal (9 == 9)
3. Apply delta vector [-1, +1, 0, 0] to [A,B,C,D]
4. Calculate new levels:
   - A: max(0, 9 + (-1)) = 8
   - B: max(0, 9 + 1) = 10
   - C: max(0, 6 + 0) = 6
   - D: max(0, 4 + 0) = 4
5. Output final levels [8, 10, 6, 4]

## Cautions
- Assumes delta rules are correctly implemented
- Requires accurate comparison case determination
- No other valves are active during this operation

Current observations and environment feedback always override this skill.