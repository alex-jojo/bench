# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve, applying standardized comparison and adjustment rules.

## Possible Strategies
1. Identify the valve and its connected tanks (V2 connects B and C)
2. Compare the levels of connected tanks (B=6, C=7) to determine the comparison type (LOW)
3. Apply V2's adjustment rule for LOW comparison (decrease C by 1)
4. Apply changes simultaneously to all tanks
5. Clamp any negative values to zero

## Retrieved Lessons
- Tank comparison rules from tank-comparison-adjustment skill
- Valve impact rules from state-prediction-tk10-h19
- Shared logic delegation from state-prediction-tk10-h01
- Standardized adjustment application from state-prediction-tk10-h17

## Execution Checklist
- Verify valve is V2 (connected to B and C)
- Confirm comparison is LOW (B=6 < C=7)
- Apply V2's LOW rule: decrease C by 1
- Keep A and B unchanged
- Keep D unchanged
- Ensure all values remain non-negative

## Cautions
- Only V2 is active; other valves remain inactive
- Changes apply simultaneously to all tanks
- Values cannot go below zero
- Double-check tank connections for V2 (B-C)

Current observations and environment feedback always override this skill.