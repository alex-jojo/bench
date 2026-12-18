# Valve Comparison Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed delta vectors to all four tanks simultaneously based on the comparison of a valve's connected tanks. This mechanism ensures deterministic state transitions through comparison-driven delta application.

## Possible Strategies
1. Identify the specified valve (V1/V2/V3)
2. Compare the connected tanks to determine the comparison case (HIGH/EQUAL/LOW)
3. Retrieve the pre-defined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V2 (B-C connection)** in **LOW** comparison case (B < C) uses delta vector `[0, 0, 0, +1]` (D increases by 1)
- All deltas are applied simultaneously to all four tanks
- Levels are clamped to zero if negative

## Execution Checklist
1. Confirm valve identity: V2
2. Compare B (5) and C (8): 5 < 8 → LOW
3. Retrieve delta: `[0, 0, 0, +1]`
4. Apply delta to all tanks:
   - A: 9 + 0 = 9
   - B: 5 + 0 = 5
   - C: 8 + 0 = 8
   - D: 1 + 1 = 2
5. Clamp values: All values are non-negative

## Cautions
- Assumes correct comparison case determination
- Requires valid delta rules for specified valve
- No other valves are active

Current observations and environment feedback always override this skill.