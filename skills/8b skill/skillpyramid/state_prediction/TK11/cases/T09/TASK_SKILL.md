# Valve V3 Level Prediction for LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the new water levels in all four tanks after opening valve V3 with a LOW comparison case between tanks C and D.

## Possible Strategies
1. Confirm valve action is V3 (connected to C and D)
2. Verify comparison_case is LOW (C < D) using before state [3, 7, 1, 9]
3. Retrieve delta vector from valve-delta-rules for V3-LOW: [0, +1, 0, 0]
4. Apply delta to all tanks simultaneously
5. Clamp negative values to zero (not needed in this case)

## Retrieved Lessons
- **Valve Delta Rules**: V3 LOW comparison uses delta [0, +1, 0, 0] (only B increases by 1)
- **State Prediction**: Apply delta to all tanks even if unrelated to the valve
- **Clamping**: Ensure no tank level falls below zero

## Execution Checklist
1. **Confirm Valve**: Action is V3 (connected to C and D)
2. **Check Comparison**: C=1 < D=9 → LOW
3. **Apply Delta**: 
   - A: 3 + 0 = 3
   - B: 7 + 1 = 8
   - C: 1 + 0 = 1
   - D: 9 + 0 = 9
4. **Clamp Values**: All values ≥ 0

## Cautions
- Ensure correct tank comparison for V3 (C vs D)
- Verify delta vector applicability for V3-LOW
- Handle zero clamping for negative values (not needed here)

Current observations and environment feedback always override this skill.