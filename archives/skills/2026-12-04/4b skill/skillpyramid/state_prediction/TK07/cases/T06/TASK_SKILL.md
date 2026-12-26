# Valve V2 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 with a LOW comparison between B and C, applying deterministic changes and clamping negative values to zero.

## Possible Strategies
1. Identify the comparison result (LOW) between tanks B and C.
2. Apply V2's effect based on the comparison: B increases by 1, C decreases by 1.
3. Clamp all tank levels to ≥0 after applying changes.

## Retrieved Lessons
- **valve-impact-rules**: Defines V2's effect for LOW comparison (B+1, C-1).
- **valve-impact-rules-framework**: Ensures deterministic, simultaneous changes to assigned tanks.
- **state-prediction-tk07-h03**: Confirms LOW comparison logic for V2 (B+1, C-1).

## Execution Checklist
- **Check comparison**: Verify B < C (LOW).
- **Apply V2 effect**: 
  - B = current B + 1
  - C = current C - 1
- **Clamp values**: Set any tank level below 0 to 0.
- **Output final levels**: [A, B, C, D] after changes.

## Cautions
- Ensure comparison is correctly evaluated before applying valve effects.
- Clamp values to zero if necessary.
- No other valves are active; only V2's assigned tanks (B and C) are modified.
- Changes are applied simultaneously, not sequentially.

Current observations and environment feedback always override this skill.