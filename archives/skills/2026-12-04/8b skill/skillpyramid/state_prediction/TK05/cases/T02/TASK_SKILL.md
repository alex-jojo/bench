# Valve Effect Prediction (TK05)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the pre-opening comparison between its connected tanks (HIGH, EQUAL, LOW). Applies fixed adjustment rules for each comparison case.

## Possible Strategies
1. Identify the valve's connected tanks (V2 connects B and C)
2. Verify the initial comparison between connected tanks (EQUAL)
3. Apply V2's fixed adjustment pattern for EQUAL comparison
4. Enforce non-negative levels (zero out negative values)

## Retrieved Lessons
- **Valve V2 (B-C) EQUAL Adjustment**: Based on observed examples, when B and C are equal, the adjustment involves:
  - A decreases by 1
  - C increases by 1
  - D decreases by 1
- **Simultaneous Changes**: All adjustments occur at once
- **Zero Clamping**: Any negative levels are set to zero

## Execution Checklist
- **Valve Identification**: Confirm V2 connects tanks B and C
- **Comparison Verification**: Confirm B=4 and C=4 (EQUAL)
- **Apply Adjustment**:
  - A: 3 → 3-1=2
  - B: 4 (unchanged)
  - C: 4 → 4+1=5
  - D: 8 → 8-1=7
- **Zero Clamping**: All levels are non-negative

## Cautions
- Ensure all adjustments are applied simultaneously
- Verify zero-clamping for negative values (not needed in this case)
- Only apply V2's rules; other valves remain inactive

Current observations and environment feedback always override this skill.