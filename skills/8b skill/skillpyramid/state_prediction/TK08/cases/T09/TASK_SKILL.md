# Valve Operation Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve with a known comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and comparison case (LOW/EQUAL/HIGH)
2. Retrieve the corresponding delta vector from the valve rules
3. Apply the delta vector to all four tanks simultaneously
4. Clamp all values to ensure non-negative results

## Retrieved Lessons
- **Valve Delta Vectors**: Use standardized delta vectors from the valve-delta-vectors-for-comparison-cases skill
- **Comparison Logic**: Determine comparison case by comparing connected tanks before valve operation
- **Delta Application**: Apply delta vectors to all four tanks even if not directly connected to the valve
- **Clamping**: Set any negative result to zero

## Execution Checklist
1. **Identify Valve**: Confirm action is V1 (A & B tanks)
2. **Determine Comparison**: Compare A and B tanks (9 vs 9) → EQUAL
3. **Retrieve Delta**: Use V1 EQUAL delta vector [+1, -1, -1, 0]
4. **Apply Delta**:
   - A: 9 + 1 = 10
   - B: 9 - 1 = 8
   - C: 7 - 1 = 6
   - D: 9 + 0 = 9
5. **Clamp Values**: All values are non-negative

## Cautions
- Only applies to V1 EQUAL cases (other cases not supported)
- Delta vectors affect all four tanks regardless of connection
- No negative values in this case, but clamping is required for potential negative results

Current observations and environment feedback always override this skill.