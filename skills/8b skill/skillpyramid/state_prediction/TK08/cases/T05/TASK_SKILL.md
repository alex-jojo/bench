# Predict Water Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1/V2/V3) with a known comparison case (LOW/EQUAL/HIGH) between its connected tanks.

## Possible Strategies
1. Identify the valve (V3) and comparison case (HIGH) from the input
2. Retrieve the delta vector for V3 HIGH from the valve-delta-vectors-for-comparison-cases skill
3. Apply the delta vector [-1, 0, 0, -1] to all four tanks simultaneously
4. Clamp all values to ≥0

## Retrieved Lessons
- For V3 HIGH (C > D), the delta vector is [-1, 0, 0, -1] (from valve-delta-vectors-for-comparison-cases)
- Apply delta vectors to all four tanks even if not directly connected to the valve
- Clamp negative values to zero

## Execution Checklist
- Verify valve is V3
- Confirm comparison case is HIGH (C=7 > D=4)
- Apply delta vector [-1, 0, 0, -1] to [9, 3, 7, 4]
- Calculate new levels: 
  - A: max(0, 9-1) = 8
  - B: max(0, 3+0) = 3
  - C: max(0, 7+0) = 7
  - D: max(0, 4-1) = 3

## Cautions
- Ensure comparison is based on original before state [9, 3, 7, 4]
- Apply delta vector simultaneously to all tanks
- No other valves are active
- No negative values to clamp

Current observations and environment feedback always override this skill.