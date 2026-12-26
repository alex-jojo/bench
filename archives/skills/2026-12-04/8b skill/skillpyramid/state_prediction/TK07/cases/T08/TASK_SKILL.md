# Valve V3 Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening valve V3, applying comparison-based adjustments and ensuring zero-clamping constraints.

## Possible Strategies
1. Identify the connected tanks for V3 (C and D)
2. Verify the comparison state (LOW) between C and D
3. Apply the standardized adjustment rules for V3's LOW comparison
4. Clamp all tank levels to non-negative values

## Retrieved Lessons
- **Valve Adjustment Logic**: For V3 (C-D), LOW comparison triggers C+1 and D-1 adjustments (from valve-adjustment-based-on-comparison).
- **Zero-Clamping**: All tanks must be set to zero if negative (from state-prediction-tk07-h04).
- **Simultaneous Changes**: Adjustments apply to all four tanks even if not directly connected (from state-prediction-tk07-h07).

## Execution Checklist
1. **Verify Valve**: Confirm action is V3 (connected to C and D)
2. **Check Comparison**: Ensure comparison is LOW (C < D) before activation
3. **Apply Adjustments**:
   - Tank C: 8 → 8 + 1 = 9
   - Tank D: 9 → 9 - 1 = 8
   - Tanks A and B remain unchanged at 6 and 5
4. **Clamp Values**: All values are non-negative, no changes needed
5. **Return Result**: Final levels [6, 5, 9, 8]

## Cautions
- Ensure the comparison is between the correct tanks (C and D)
- Verify adjustments are applied simultaneously
- Confirm zero-clamping is enforced for all tanks
- Validate the comparison state matches the valve's connected tanks

Current observations and environment feedback always override this skill.