# Valve Effect Prediction for V2 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 when B and C are equal, applying fixed four-tank changes based on the comparison state.

## Possible Strategies
1. Evaluate the comparison between B and C (EQUAL).
2. Apply V2's fixed effect for EQUAL comparison (no change to B or C).
3. Update all four tanks based on the valve's effect.
4. Clamp negative values to zero.

## Retrieved Lessons
- **valve-effect-inference-abstract**: Uses comparison states (LOW, EQUAL, HIGH) to determine valve effects.
- **state-prediction-tk08-h07**: Defines V2's effect for HIGH (B > C) as B+1 and C-1, but no rule for EQUAL.
- **state-prediction-tk08-h20**: Specifies that for V2, EQUAL (B = C) results in no change to B or C.

## Execution Checklist
- **Evaluate Comparison**: Confirm B and C are equal (1 == 1).
- **Apply V2 Effect**: No change to B or C (remain 1).
- **Update All Tanks**: A and D remain unchanged (4 and 9).
- **Clamp Negative Values**: All values are non-negative, so no adjustment needed.

## Cautions
- Assumes comparison state is accurately evaluated before applying valve effects.
- No cross-benchmark assumptions; relies on provided rules.
- If the comparison state is not EQUAL, use other rules (e.g., HIGH or LOW) from retrieved skills.