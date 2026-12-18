# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and comparison case (HIGH/EQUAL/LOW)
2. Retrieve the corresponding delta vector from the valve rules
3. Apply the delta vector to all four tanks simultaneously
4. Clamp any negative values to zero

## Retrieved Lessons
- **V1 (A & B) HIGH**: Δ = [0, +1, 0, 0] (increase B by 1)
- **Clamping**: All updates are clamped to ≥0
- **Simultaneous Application**: Delta vector affects all four tanks even if not directly connected

## Execution Checklist
1. **Identify Valve**: Confirm action is V1 (A & B comparison)
2. **Verify Comparison**: Confirm comparison case is HIGH (A > B)
3. **Apply Delta**: Use Δ = [0, +1, 0, 0] for V1 HIGH
4. **Calculate New Levels**:
   - A: 7 + 0 = 7
   - B: 5 + 1 = 6
   - C: 7 + 0 = 7
   - D: 6 + 0 = 6
5. **Clamp Values**: All values are ≥0, no changes needed

## Cautions
- Only applies to V1 HIGH cases (A > B)
- Delta vectors affect all four tanks simultaneously
- No examples exist for V1 EQUAL or V2/V3 cases
- Always verify comparison case calculation before applying deltas

Current observations and environment feedback always override this skill.