# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve with EQUAL comparison case between its connected tanks.

## Possible Strategies
1. Confirm valve identity (V3) and its tank connections (C&D)
2. Verify EQUAL comparison case between C and D (both 8)
3. Retrieve delta vector for V3 EQUAL: [1, 0, 0, 0]
4. Apply delta vector to all four tanks simultaneously
5. Clamp values to ≥0 (no clamping needed here)

## Retrieved Lessons
- V3 EQUAL case uses delta [1, 0, 0, 0] (from valve-delta-vectors-for-comparison-cases)
- All tanks receive delta updates even if not directly connected to valve
- Clamping ensures no negative values (automatic in this case)

## Execution Checklist
1. Confirm valve is V3 (action parameter)
2. Verify C and D levels are equal (8 and 8)
3. Apply delta vector [1, 0, 0, 0] to all tanks:
   - A: 4 + 1 = 5
   - B: 6 + 0 = 6
   - C: 8 + 0 = 8
   - D: 8 + 0 = 8
4. Output final levels [5, 6, 8, 8]

## Cautions
- Delta vectors affect all tanks even if not directly connected
- Always verify comparison case matches before applying deltas
- No clamping needed here as all results are non-negative

Current observations and environment feedback always override this skill.