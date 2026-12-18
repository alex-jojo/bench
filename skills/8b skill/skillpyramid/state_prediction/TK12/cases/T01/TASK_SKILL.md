# Predict Valve Impact on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the initial levels and a comparison case (HIGH, EQUAL, LOW) between its connected tanks.

## Possible Strategies
1. **Identify Valve Connections**: 
   - V1 connects A and B
   - V2 connects B and C
   - V3 connects C and D
2. **Determine Comparison Case**: 
   - For V2, compare B and C. Since B=3 < C=4, the case is LOW.
3. **Apply Delta Vector**: 
   - For V2 LOW, delta is [0, 0, +1, -1]
4. **Simultaneous Updates**: 
   - A: 4 + 0 = 4
   - B: 3 + 0 = 3
   - C: 4 + 1 = 5
   - D: 4 + (-1) = 3

## Retrieved Lessons
- **Valve Delta Rules**: V2 LOW case uses [0, 0, +1, -1] (observed in H02, H09, H15)
- **Simultaneous Updates**: All tanks are updated at once with zero-clamping applied

## Execution Checklist
- Verify valve is V2 (B-C connection)
- Confirm comparison case is LOW (B < C)
- Apply delta vector [0, 0, +1, -1] to all tanks
- Clamp negative values to zero (not needed here)

## Cautions
- Ensure comparison case matches initial state
- Apply delta to all four tanks even if valve connects only two
- Trajectory H03 shows potential data inconsistencies

Current observations and environment feedback always override this skill.