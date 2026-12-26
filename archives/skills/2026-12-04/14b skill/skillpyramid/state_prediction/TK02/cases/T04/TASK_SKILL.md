# Valve Adjustment Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A', B', C', D'] after opening a specified valve (V1, V2, or V3) based on the comparison state (LOW, EQUAL, HIGH) between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to confirm the given comparison state
3. Apply the predefined delta adjustments for the valve-comparison pair
4. Clamp any negative values to zero

## Retrieved Lessons
- **valve-adjustment-based-on-tank-comparison**: General framework for valve adjustment based on tank comparison states.
- **state-prediction-tk02-h06**: Confirms that when V3 is opened and C is HIGH compared to D (C > D), C increases by 1 (e.g., C:10 → 11).
- **state-prediction-tk02-h08**: Supports the rule that V3 with HIGH comparison (C > D) increases C by 1.
- **state-prediction-tk02-h16**: Provides context for valve behavior under different comparison states but lacks direct evidence for V3-HIGH.

## Execution Checklist
1. Confirm the valve is V3 and its assigned tanks are C and D.
2. Verify the comparison state is HIGH (C > D) using the before levels [1, 9, 10, 2] (C=10, D=2).
3. Apply the rule from **state-prediction-tk02-h06**: Increase C by 1 when V3 is opened under HIGH comparison.
4. Update the levels: [A=1, B=9, C=11, D=2].
5. Clamp any negative values to zero (not needed here).

## Cautions
- Conflicting rules exist in retrieved skills for V3-HIGH (e.g., h13 suggests increasing D instead of C). Prioritize rules with higher relevance scores (e.g., h06).
- No explicit rules for V3-HIGH in some skills; rely on most consistent evidence.
- Ensure no tank levels fall below zero after adjustments.

Current observations and environment feedback always override this skill.