# Valve Effect Prediction for V2 with Equal B and C Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 when B and C are equal, based on comparison-driven valve effects.

## Possible Strategies
1. Use the EQUAL comparison between B and C to determine V2's fixed effect.
2. Apply the effect to B and C simultaneously.
3. Clamp results to non-negative values.

## Retrieved Lessons
- **valve-effects-comparison-pattern**: Valve effects are determined by tank comparisons (B=C for V2).
- **state-prediction-tk11-h10**: For V2's EQUAL comparison, B decreases by 1 and C decreases by 1.
- **state-prediction-tk11-h09**: For V2's EQUAL comparison, B remains unchanged and C increases by 1 (conflicting with h10).

## Execution Checklist
- **Check comparison result**: Confirm B and C are equal (current values: B=4, C=4).
- **Apply V2's EQUAL effect**: Decrease B by 1, decrease C by 1.
- **Update tank levels**: A remains 9, B becomes 3, C becomes 3, D remains 2.
- **Clamp values**: All levels are non-negative, so no changes needed.

## Cautions
- **Inconsistent rules**: Retrieved skills (h09 vs h10) conflict on V2's EQUAL effect. Prioritize h10's example from trajectory H10.
- **Fixed effects**: Assume valve effects are fixed per comparison type, not dependent on absolute tank values.
- **Environment feedback**: Current observation overrides any theoretical inconsistencies.

Current observations and environment feedback always override this skill.