# Valve Comparison Adjustment for TK03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) based on pre-open comparison states (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Confirm the comparison state between connected tanks (B-C for V2).
2. Apply deterministic adjustments for the specified valve and comparison.
3. Clamp negative levels to zero.

## Retrieved Lessons
- **Valve V2 (B-C) LOW**: B decreases by 1, C increases by 1. Other tanks (A and D) remain unchanged.
- **Clamping**: Ensure no tank levels drop below zero.
- **Simultaneous Changes**: All adjustments occur at once for the specified valve.

## Execution Checklist
- **Input Validation**: Confirm initial levels [2, 4, 8, 3] and comparison LOW (B=4 < C=8).
- **Apply V2 LOW Rule**: 
  - B = 4 - 1 = 3
  - C = 8 + 1 = 9
  - A and D remain unchanged (2 and 3).
- **Clamp Levels**: All values are non-negative, no clamping needed.
- **Output**: Final levels [2, 3, 9, 3].

## Cautions
- Assumes fixed adjustment rules for V2 LOW.
- No effect on tanks not directly connected to V2 (A and D).
- Verify comparison state before applying changes.
Current observations and environment feedback always override this skill.