# Valve Effect Prediction for V3 (EQUAL Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V3 when the comparison between tanks C and D is EQUAL.

## Possible Strategies
1. **Identify Valve Assignment**: V3 affects tanks C and D.
2. **Apply EQUAL Comparison Rule**: When C = D, D increases by 1, and C remains unchanged.
3. **Simultaneous Updates**: Adjust C and D based on the rule.
4. **Clamp to Zero**: Ensure all levels are non-negative.

## Retrieved Lessons
- **valve-effect-determination-based-on-tank-comparison**: Uses comparison between assigned tanks (C/D) to determine valve effects. For EQUAL, D increases by 1, C remains unchanged.

## Execution Checklist
- **Check Comparison**: Confirm C and D are equal (as per input: 5 and 5).
- **Apply Effect**: D increases by 1 (5 → 6), C remains 5.
- **Validate Changes**: No other tanks are modified; A and B stay at 8 and 1.
- **Clamp Values**: All levels are non-negative (8, 1, 5, 6).

## Cautions
- Assumes predefined effects for EQUAL comparison (D +1, C unchanged).
- No actionable commands required since the task is purely predictive.
- Current observations (before, action, comparison) override all logic.