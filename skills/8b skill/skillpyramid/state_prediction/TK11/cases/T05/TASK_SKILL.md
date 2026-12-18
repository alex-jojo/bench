# Predict Valve Impact on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) with a HIGH comparison case between connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks.
2. Compare the levels of the connected tanks to confirm the HIGH status.
3. Retrieve the delta vector for the specified valve and comparison case from the standardized rules.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp any tank level below zero to zero.

## Retrieved Lessons
- **Valve Delta Rules**: Use the predefined delta vectors for each valve and comparison case to calculate level changes.
- **HIGH Comparison Handling**: For V1 (A-B), HIGH means A > B; apply the corresponding delta vector.
- **Simultaneous Updates**: All four tanks are updated with the delta vector at the same time.

## Execution Checklist
1. **Identify Valve and Comparison Case**:
   - Valve: V1 (connected to A and B)
   - Comparison: HIGH (A > B)
2. **Retrieve Delta Vector**:
   - For V1 HIGH: `[0, +1, 0, 0]` (B increases by 1)
3. **Apply Delta Vector**:
   - A: 7 + 0 = 7
   - B: 4 + 1 = 5
   - C: 9 + 0 = 9
   - D: 8 + 0 = 8
4. **Clamp Negative Values**:
   - All values are non-negative; no clamping needed.

## Cautions
- Ensure the delta vector matches the valve and comparison case exactly.
- Apply all updates simultaneously to maintain consistency.
- Verify that no tank level falls below zero after applying the delta.

Current observations and environment feedback always override this skill.