# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening a single valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Determine the effect based on the comparison result (HIGH, EQUAL, or LOW).
3. Apply the fixed tank-level changes for the valve's effect.
4. Clamp any resulting tank level below zero to zero.

## Retrieved Lessons
- **Valve Effects Based on Comparison**: For V1, when the comparison is HIGH (A > B), the effect is to increase A by 1 and decrease B by 1 (inferred from LOW case pattern).
- **Valve Effect Inference Based on Comparison**: V1's effect for HIGH is consistent with the pattern observed in LOW cases.
- **Valve Effects Based on Comparison**: Conflicting rules for V2's HIGH case are acknowledged, but V1's behavior is consistent.

## Execution Checklist
1. **Identify Valve and Tanks**: Confirm the valve (V1) and its assigned tanks (A and B).
2. **Compare Tanks**: Check the comparison between A (7) and B (4). Since A > B, the comparison is HIGH.
3. **Apply Effect**: For V1's HIGH comparison, increase A by 1 and decrease B by 1.
4. **Update Levels**: 
   - A: 7 + 1 = 8
   - B: 4 - 1 = 3
   - C and D remain unchanged: 9 and 8.
5. **Clamp Values**: Ensure all levels are non-negative (already satisfied).

## Cautions
- Ensure the comparison is between the valve's specific assigned tanks.
- Conflicting rules for other valves (e.g., V2) are acknowledged but not applied here.
- Always verify that changes are within -1, 0, or +1 for each tank.