# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparison outcomes between assigned tanks.

## Possible Strategies
1. Analyze the comparison result between the valve's assigned tanks.
2. Apply the valve-specific delta rules based on the comparison.
3. Calculate new tank levels and clamp values to zero or higher.

## Retrieved Lessons
- **valve-effects-comparison-pattern**: The valve's effect is determined by the comparison between its assigned tanks. For V1 (A and B), HIGH (A > B) implies a specific delta change.
- **state-prediction-tk11-h10**: For V1, when the comparison is LOW (A < B), A increases by 1 and B decreases by 1. For HIGH (A > B), the effect is inferred as B increases by 1 and A decreases by 1.
- **state-prediction-tk11-h15**: V1's effect for HIGH (A > B) is not explicitly defined, but the pattern from LOW (A < B) suggests a reversal of changes.

## Execution Checklist
1. **Compare assigned tanks**: For V1, compare A (7) and B (6). Result: HIGH.
2. **Apply valve-specific delta**:
   - **HIGH (A > B)**: B increases by 1, A decreases by 1.
3. **Calculate new levels**:
   - A: 7 - 1 = 6
   - B: 6 + 1 = 7
   - C and D remain unchanged: 7, 4
4. **Clamp values**: All levels are non-negative, so no changes needed.

## Cautions
- Assumes comparison logic is consistent across instances.
- Inconsistent rules for V2 and V3 may require further validation.
- The inferred effect for V1 HIGH is based on pattern from LOW case and may not be universally applicable.