# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/LOW/EQUAL) of connected tanks

## Possible Strategies
1. Use valve-comparison-logic to determine the comparison state of connected tanks
2. Apply valve-specific delta rules based on the comparison state
3. Clamp any negative levels to zero

## Retrieved Lessons
- valve-comparison-logic: Determines comparison state (HIGH/LOW/EQUAL) for connected tanks before valve action
- state-prediction-tk08-h13: For V2 EQUAL, applies [-1, -1, 0, 0] delta to tanks
- state-prediction-tk08-h01: Confirms V2 action rules depend on comparison state

## Execution Checklist
1. Identify connected tanks for V2: B (LEFT) and C (RIGHT)
2. Confirm comparison state is EQUAL (B = C)
3. Apply delta rules from state-prediction-tk08-h13 for V2 EQUAL:
   - Decrease B by 1 (from 1 to 0)
   - Decrease C by 1 (from 1 to 0)
   - A and D remain unchanged
4. Clamp any negative levels to zero (not needed here)
5. Return final levels [A, B, C, D] = [4, 0, 0, 9]

## Cautions
- Only applies to tested comparison states in retrieved skills
- Untested scenarios (e.g., V2 HIGH) may have different rules
- Always verify deltas are applied simultaneously

Current observations and environment feedback always override this skill.