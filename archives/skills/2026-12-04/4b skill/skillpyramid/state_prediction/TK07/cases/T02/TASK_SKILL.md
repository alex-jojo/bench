# Valve V3 High Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after activating V3 with a HIGH comparison between C and D, applying deterministic effects to tanks C and D while maintaining nonnegative values.

## Possible Strategies
1. **Analyze pre-activation comparison**: Confirm C > D (HIGH) for V3.
2. **Apply V3's fixed effect**: Increase C by 1 (per valve-impact-rules for V3 HIGH).
3. **Clamp values**: Ensure all tanks remain nonnegative after changes.

## Retrieved Lessons
- **valve-impact-rules**: V3 HIGH → C increases by 1, D unchanged.
- **valve-impact-rules-framework**: Only C and D are modified for V3.
- **state-prediction-tk07-h03**: V3 HIGH results in C+1, D stays same.

## Execution Checklist
- Verify comparison is HIGH (C > D).
- Apply C → +1, D → 0 changes.
- Clamp all tanks to ≥0 (no clamping needed here).
- Output final [A, B, C, D] levels.

## Cautions
- Only modify C and D for V3; do not alter A or B.
- Ensure HIGH comparison is correctly interpreted (C > D).
- No other valves are active; only V3's effect applies.
- Clamping is required if any tank drops below zero (not applicable here).

Current observations and environment feedback always override this skill.