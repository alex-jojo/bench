# Predict Valve Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks' levels from the initial state
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- For V1 (A-B) with EQUAL comparison: 
  - Delta vector is [-1, 0, 0, 0] (observed in multiple trajectories)
  - A decreases by 1, other tanks remain unchanged

## Execution Checklist
- Confirm valve is V1
- Verify comparison case is EQUAL (A=1, B=1)
- Apply delta [-1, 0, 0, 0] to [1, 1, 8, 6]
- Calculate next_state: 
  - A: max(0, 1-1) = 0
  - B: max(0, 1+0) = 1
  - C: max(0, 8+0) = 8
  - D: max(0, 6+0) = 6

## Cautions
- Ensure comparison is evaluated using original before state
- Verify delta vector matches observed examples (e.g., H01, H04)
- All four tanks are updated simultaneously regardless of valve connection

Current observations and environment feedback always override this skill.