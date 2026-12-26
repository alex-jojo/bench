# Valve Effect Inference for V1 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V1 when the A-B comparison is EQUAL, applying fixed four-tank changes based on the comparison state.

## Possible Strategies
1. **Evaluate Comparison**: Confirm the comparison between A and B is EQUAL.
2. **Apply V1's Fixed Changes**: Use the fixed four-tank changes for V1 when the comparison is EQUAL.
3. **Clamp Negative Values**: Ensure all tank levels are nonnegative after changes.

## Retrieved Lessons
- **valve-effect-inference-abstract**: Apply fixed changes based on comparison states (EQUAL for V1).
- **valve-effect-inference-tk08-h01**: Specific logic for V1 in EQUAL comparison (no change to A/B).
- **state-prediction-tk08-h15**: V1's EQUAL comparison results in no change to A or B.

## Execution Checklist
1. **Check Comparison**: Confirm A and B are equal (9 == 9).
2. **Apply V1 Effect**: 
   - No change to A or B (remain 9).
   - No change to C or D (remain 7 and 9).
3. **Clamp Values**: All levels are nonnegative, so no clamping needed.
4. **Output Result**: Final levels [9, 9, 7, 9].

## Cautions
- Assumes fixed changes for EQUAL comparisons; may need adjustment if environment facts differ from benchmark assumptions.
- No changes to C or D when V1 is active and comparison is EQUAL.
- Always verify with environment feedback if discrepancies arise.