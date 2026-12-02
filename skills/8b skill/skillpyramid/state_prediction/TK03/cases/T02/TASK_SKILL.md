# Valve Opening State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, using deterministic adjustment rules based on pre-action comparisons.

## Possible Strategies
1. Verify the valve-to-tank mapping (V3 connects C and D)
2. Compare the levels of connected tanks (C and D) to confirm the comparison result (HIGH)
3. Apply the fixed adjustment rules for the specified valve and comparison
4. Clamp any negative levels to zero

## Retrieved Lessons
- **Valve V3 (C-D) HIGH adjustment**: C decreases by 1, D increases by 1 (from valve-comparison-adjustment)
- **Simultaneous changes**: All four tanks are updated at once (from task_instruction)
- **Clamping rule**: Levels below zero are set to zero (from task_instruction)

## Execution Checklist
- Confirm valve V3 connects tanks C and D
- Verify initial levels: [4, 9, 6, 3]
- Compare C (6) and D (3): C > D → HIGH
- Apply V3's HIGH adjustment: C decreases by 1 (6 → 5), D increases by 1 (3 → 4)
- Maintain A (4) and B (9) unchanged
- Final levels: [4, 9, 5, 4]

## Cautions
- Assumes comparison results are accurate
- Requires correct valve-to-tank mapping
- No other valves are active
- Clamping to zero is applied if needed

Current observations and environment feedback always override this skill.