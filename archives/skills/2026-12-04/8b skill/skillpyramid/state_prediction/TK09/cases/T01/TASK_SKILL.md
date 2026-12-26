# Valve Effect Prediction for HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks, with HIGH indicating the left tank exceeds the right.

## Possible Strategies
1. Verify the comparison state between the valve's connected tanks using the before levels
2. Apply the fixed adjustment pattern for HIGH comparison for the specified valve
3. Calculate new levels with simultaneous changes to all affected tanks
4. Clamp all tank levels to zero if negative

## Retrieved Lessons
- Valve V1 (A & B) with HIGH comparison: A decreases by 1, C increases by 1, D increases by 1
- All changes apply simultaneously to affected tanks
- Tank levels cannot go below zero

## Execution Checklist
- Confirm the comparison between connected tanks (A > B for V1) before applying changes
- Apply the following adjustments for HIGH comparison with V1:
  - Tank A: before - 1
  - Tank C: before + 1
  - Tank D: before + 1
  - Tank B: remains unchanged
- Verify all calculated levels are non-negative

## Cautions
- Ensure comparison is evaluated before any level changes
- Verify all tank levels remain non-negative after adjustments
- Confirm valve effects apply to all connected tanks simultaneously
- Do not apply rules from other comparison states (LOW/EQUAL)

Current observations and environment feedback always override this skill.