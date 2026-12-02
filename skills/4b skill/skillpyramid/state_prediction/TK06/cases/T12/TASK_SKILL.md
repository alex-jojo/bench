# Valve-Driven Tank Level Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparison between assigned tanks. Specifically, for valve V3 (C and D), when comparison is EQUAL, no changes occur.

## Possible Strategies
1. Identify valve's assigned tanks (C and D for V3)
2. Determine comparison result (EQUAL in this case)
3. Apply pre-defined valve adjustments (no change for EQUAL)
4. Clamp values to non-negative (not needed here)

## Retrieved Lessons
- **state-prediction-tk06-h15**: For V3, EQUAL comparison results in no changes to C and D.
- **valve-driven-tank-level-prediction**: EQUAL comparison triggers no adjustments.
- **state-prediction-tk06-h19**: V3's EQUAL case has no effect on C/D.

## Execution Checklist
- **Check valve assignment**: V3 affects tanks C and D.
- **Compare C and D**: 5 vs 5 → EQUAL.
- **Apply EQUAL rule**: No changes to C or D.
- **Final levels**: [8, 6, 5, 5] (no modifications needed).

## Cautions
- Assumes comparison result directly maps to pre-defined adjustments.
- No changes are made when comparison is EQUAL for V3.
- Current observations override any potential edge cases.