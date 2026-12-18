# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts water levels in four tanks after opening a specified valve with a known comparison case between connected tanks.

## Possible Strategies
1. Identify the valve (V1) and comparison case (HIGH) from the input
2. Retrieve the delta vector for V1 HIGH from the standardized rules
3. Apply the delta vector to all four tanks simultaneously
4. Clamp values to ensure non-negative results

## Retrieved Lessons
- Valve V1 (A & B) with HIGH comparison case uses delta vector [0, +1, 0, 0]
- Delta vectors are applied to all four tanks even if not directly connected to the valve
- Negative values must be clamped to zero

## Execution Checklist
1. Confirm valve is V1 and comparison case is HIGH
2. Apply delta vector [0, +1, 0, 0] to all tanks:
   - A: 4 + 0 = 4
   - B: 2 + 1 = 3
   - C: 4 + 0 = 4
   - D: 2 + 0 = 2
3. Verify all values are non-negative (no clamping needed)

## Cautions
- This solution assumes the delta vector for V1 HIGH is available and correctly applied
- No other comparison cases or valves are considered
- The delta vector affects all four tanks as per the rules

Current observations and environment feedback always override this skill.