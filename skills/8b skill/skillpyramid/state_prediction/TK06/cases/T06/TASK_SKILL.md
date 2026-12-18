# Valve Change Prediction for V1-HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening valve V1 with a HIGH comparison case between tanks A and B.

## Possible Strategies
1. Confirm valve action is V1
2. Compare A and B levels to verify HIGH state (A > B)
3. Retrieve delta vector for V1-HIGH case from predefined rules
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **Valve V1-HIGH Delta**: [ +1, 0, -1, +1 ] (from state-prediction-tk06-h01)
- **Clamping Rule**: Ensure all tank levels are non-negative using max(0, before[i] + delta[i])

## Execution Checklist
1. **Validate Valve**: Confirm action is V1
2. **Check Comparison**: Verify A (10) > B (6) = TRUE (HIGH)
3. **Apply Delta**:
   - A: 10 + 1 = 11
   - B: 6 + 0 = 6
   - C: 4 + (-1) = 3
   - D: 10 + 1 = 11
4. **Clamp Values**: All values are non-negative, no changes needed

## Cautions
- Assumes delta rules are predefined for V1-HIGH
- Requires valid comparison case input (HIGH in this case)
- No untested scenarios for this specific valve-comparison combination

Current observations and environment feedback always override this skill.