# Valve V3 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 with a comparison case of LOW.

## Possible Strategies
1. **Identify the valve**: Confirm the valve is V3 (assigned to tanks C and D).
2. **Determine comparison case**: Compare tanks C and D. Since C (7) < D (9), the comparison case is LOW.
3. **Retrieve delta vector**: Use the delta vector for V3 and LOW comparison case, which is [-1, 0, -1, 0].
4. **Apply delta vector**: Update all four tanks using the delta vector.
5. **Clamp negative values**: Ensure all tank levels are nonnegative.

## Retrieved Lessons
- **V3 LOW delta**: [-1, 0, -1, 0] (from state-prediction-tk02-h03 and state-prediction-tk02-h13).
- **Comparison logic**: LOW means C < D, so apply the specific delta for this case.
- **Delta application**: Apply the same vector to all four tanks, even if the valve only affects two.

## Execution Checklist
- **Confirm valve**: Action is V3.
- **Compare C and D**: Check if C < D (7 < 9 → LOW).
- **Apply delta vector**: 
  - A: 9 + (-1) = 8
  - B: 6 + 0 = 6
  - C: 7 + (-1) = 6
  - D: 9 + 0 = 9
- **Clamp values**: All values are nonnegative, so no changes needed.

## Cautions
- Delta vectors depend on instance-specific rules; ensure comparison case matches tank pairs for the valve.
- Conflicts in delta vectors (e.g., step 5 in h03) may indicate errors or exceptions, but the current case uses verified rules.
- Always verify the delta vector against the provided trajectory or rules if discrepancies arise.