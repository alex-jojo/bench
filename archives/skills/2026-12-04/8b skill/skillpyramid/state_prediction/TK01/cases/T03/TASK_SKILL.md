# Predict Valve Effect on Tanks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when a valve (V1, V2, or V3) is opened by applying comparison-based adjustments to its connected tanks.

## Possible Strategies
1. Identify the valve and its connected tanks (V3 connects C and D).
2. Compare the current levels of the connected tanks (C=6 vs D=2) to determine the comparison type (HIGH).
3. Apply the valve-specific adjustment rule for HIGH comparisons: increase the left tank (C) by 1.
4. Clamp values to ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve Comparison Adjustment**: For HIGH comparisons (left > right), increase the left tank by 1 (from valve-comparison-adjustment).
- **Valve-Specific Rules**: V3 affects tanks C and D, with adjustments based on their comparison (from state-prediction-tk01-h16).
- **Clamping Values**: Ensure no tank level falls below zero after adjustments (from valve-comparison-adjustment).

## Execution Checklist
- **Identify Valve Connections**: V3 connects tanks C and D.
- **Compare Tank Levels**: C=6, D=2 → HIGH (left > right).
- **Apply Adjustment**: Increase C by 1 (6 → 7), D remains unchanged (2).
- **Clamp Values**: All levels are non-negative, no changes needed.

## Cautions
- Only V3 is active; other valves (V1, V2) remain inactive.
- Adjustments apply simultaneously to connected tanks (C and D).
- Ensure the comparison type matches the adjustment rule (HIGH → increase left tank).

Current observations and environment feedback always override this skill.