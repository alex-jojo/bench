# Predict V3 Effects with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank levels after opening V3 when the comparison between tanks C and D is EQUAL, based on fixed valve effects derived from observed patterns.

## Possible Strategies
1. Confirm the comparison between tanks C and D (EQUAL).
2. Apply V3's fixed effect for EQUAL comparison (C and D both decrease by 1).
3. Clamp all tank levels to non-negative values.

## Retrieved Lessons
- **valve-effects-comparison-pattern**: Valve effects are determined by the comparison between assigned tanks (C and D for V3).
- **state-prediction-tk11-h06**: For V3, EQUAL comparison results in C and D both decreasing by 1.
- **state-prediction-tk11-h10**: Inferred that EQUAL comparison for V3 causes C and D to decrease by 1.

## Execution Checklist
- **Check comparison**: Confirm C and D are equal (6 and 6 in this case).
- **Apply V3 effect**: Decrease C by 1, decrease D by 1.
- **Clamp values**: Ensure all tanks remain ≥ 0 (no clamping needed here).

## Cautions
- Assumes the comparison is accurately reported (EQUAL).
- Clamping is required for negative values even if not explicitly mentioned in the task.
- Inconsistent valve effects in other trajectories (e.g., V2) suggest potential edge cases, but this skill focuses on V3 with EQUAL comparison.

Current observations and environment feedback always override this skill.