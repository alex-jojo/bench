# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) based on pre-action comparisons between connected tanks, applying deterministic adjustment rules for all four tanks simultaneously.

## Possible Strategies
1. Verify valve assignment (V2 connects tanks B and C)
2. Confirm comparison type (LOW indicates B < C)
3. Apply V2's fixed adjustment pattern for LOW comparison: B decreases by 1, C increases by 1
4. Maintain A and D levels unchanged since V1 and V3 are inactive
5. Clamp negative values to zero (not needed here but required for other cases)

## Retrieved Lessons
- **Valve V2 (B-C) LOW comparison:** 
  - B decreases by 1 (3 → 2)
  - C increases by 1 (9 → 10)
  - A and D remain unchanged (8 and 9)
- **Simultaneous adjustments:** All four tanks are updated at once
- **Zero clamping:** If any tank would drop below zero, set to zero (not applicable here)

## Execution Checklist
- Confirm valve action is V2
- Verify B (3) < C (9) for LOW comparison
- Apply B↓1 (3→2) and C↑1 (9→10)
- Maintain A (8) and D (9) unchanged
- Ensure all changes occur simultaneously
- Clamp any negative values to zero

## Cautions
- Only apply V2 adjustments when B < C
- Ensure no other valves are active
- Verify comparison direction matches valve assignment (B-C for V2)
- Handle zero clamping for edge cases

Current observations and environment feedback always override this skill.