# Valve Effect Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1, given the initial levels and comparison result.

## Possible Strategies
1. **Compare A and B**: Determine if the comparison is HIGH, EQUAL, or LOW based on the initial levels.
2. **Apply V1's Effect**: Use the fixed delta rules for the comparison type (EQUAL in this case).
3. **Update Tank Levels**: Apply the deltas to tanks A and B simultaneously.
4. **Clamp Negative Values**: Ensure all tank levels are non-negative.

## Retrieved Lessons
- **valve-effects-comparison-pattern**: Valve effects are determined by the comparison between assigned tanks. For V1 (A and B), EQUAL results in A decreasing by 1 and B increasing by 1.
- **state-prediction-tk11-h06**: For V1 with EQUAL comparison, the effect is A-1 and B+1.
- **state-prediction-tk11-h10**: Confirms the EQUAL case for V1 leads to A-1 and B+1.

## Execution Checklist
1. **Check Comparison**: Confirm the comparison between A and B is EQUAL (as per input).
2. **Apply Delta**: 
   - A: 9 - 1 = 8
   - B: 9 + 1 = 10
3. **Update Other Tanks**: C and D remain unchanged (6 and 4).
4. **Validate Results**: Ensure all values are non-negative (8, 10, 6, 4).

## Cautions
- Assumes the fixed delta rules for V1's EQUAL comparison are accurate.
- No other valves are active, so only A and B are modified.
- If the comparison were different (HIGH or LOW), different deltas would apply, but this case is specifically for EQUAL.