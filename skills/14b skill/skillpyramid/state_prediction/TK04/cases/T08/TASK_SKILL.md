# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of all four tanks after opening a specified valve, using comparison-based rules and clamping negative values to zero.

## Possible Strategies
1. Identify the valve's connected tank pair (V2 connects B and C)
2. Compare the levels of connected tanks to determine state (HIGH/LOW/EQUAL)
3. Apply valve-specific delta rules based on the comparison state
4. Clamp any negative levels to zero

## Retrieved Lessons
- The tank-comparison-based-valve-effect skill provides core logic for comparing connected tanks and determining their state
- For V2 EQUAL state (as in this case), multiple trajectory-specific skills (h18, h10, h07) confirm that both B and C increase by +1
- The EQUAL state for V2 (B and C levels match) is explicitly handled in multiple skills with consistent +1/+1 adjustments

## Execution Checklist
1. Confirm valve is V2 (connected to B and C)
2. Verify initial levels [8, 9, 9, 8] show B = C (EQUAL state)
3. Apply V2 EQUAL rule: B += 1, C += 1
4. Leave A and D unchanged
5. Clamp any negative values to zero (not needed here)
6. Return final levels [8, 10, 10, 8]

## Cautions
- Only the specified valve (V2) is active; other valves remain closed
- Changes must be applied to all tanks simultaneously
- Negative values must be explicitly clamped to zero
- Rules are specific to the observed trajectories and may not generalize to untested cases

Current observations and environment feedback always override this skill.