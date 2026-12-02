# Valve Effect Prediction (TK03-H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve (V1, V2, or V3) based on pre-opening comparisons between connected tanks. Applies deterministic adjustments for resolved comparison cases.

## Possible Strategies
1. Verify valve assignment (V1 affects A-B)
2. Confirm comparison state (EQUAL between A and B)
3. Apply V1's EQUAL comparison adjustment rules
4. Clamp values to non-negative integers

## Retrieved Lessons
- **Valve-comparison-adjustment**: For V1 EQUAL, A decreases by 1 and B increases by 1
- **State-prediction-tk03-h05**: Confirms V1's EQUAL case involves A-B adjustments
- **State-prediction-tk03-h07**: Resolves unresolved cases by applying deterministic rules

## Execution Checklist
1. **Verify Comparison**: Confirm A and B are equal (9 = 9)
2. **Apply V1 EQUAL Rules**:
   - A = 9 - 1 = 8
   - B = 9 + 1 = 10
   - C and D remain unchanged (9 and 6)
3. **Clamp Values**: All values are non-negative
4. **Final Levels**: [8, 10, 9, 6]

## Cautions
- Assumes fixed adjustment rules for V1's EQUAL case
- Requires exact comparison state verification
- No indirect effects on non-connected tanks (C and D remain unchanged)

Current observations and environment feedback always override this skill.