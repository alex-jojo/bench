# Valve Delta Prediction for V3 LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply standardized delta vectors for V3 when its comparison case is LOW to compute new tank levels.

## Possible Strategies
1. Confirm V3 is the active valve
2. Verify C < D comparison (7 < 9)
3. Apply delta vector [-1, 0, -1, 0] to all tanks
4. Clamp values to ≥0

## Retrieved Lessons
- For V3 LOW (C < D), delta = [-1, 0, -1, 0] (from valve-low-delta-v1-v2-v3)
- All four tanks receive full delta vector simultaneously
- Non-connected tanks (A and B) still receive delta changes

## Execution Checklist
- Confirm valve action is V3
- Verify C < D comparison (7 < 9)
- Apply delta vector [-1, 0, -1, 0] to all tanks
- Clamp values to ≥0

## Cautions
- Delta vector is fixed for LOW comparison
- All tanks receive delta changes even if not directly connected
- No other valves are active

Current observations and environment feedback always override this skill.