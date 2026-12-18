# Predict Valve Effect on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1/V2/V3) with a given comparison case (HIGH/EQUAL/LOW) between its connected tanks.

## Possible Strategies
1. Confirm valve identity (V2 in this case)
2. Verify comparison case (LOW) between connected tanks B and C
3. Apply fixed delta vector for V2 with LOW comparison
4. Clamp negative values to zero

## Retrieved Lessons
- For V2 (B-C connection), LOW comparison uses delta [0, 0, +1, -1]
- All four tanks receive simultaneous updates
- Values below zero are clamped to zero

## Execution Checklist
- Confirm valve is V2
- Verify B (0) < C (10) for LOW comparison
- Apply delta: [0, 0, +1, -1]
- Calculate new levels: 
  - A: 5 + 0 = 5
  - B: 0 + 0 = 0
  - C: 10 + 1 = 11
  - D: 5 - 1 = 4
- Output final levels [5, 0, 11, 4]

## Cautions
- Ensure comparison is between correct tanks (B-C for V2)
- Deltas apply to all tanks simultaneously
- No negative values in this case

Current observations and environment feedback always override this skill.