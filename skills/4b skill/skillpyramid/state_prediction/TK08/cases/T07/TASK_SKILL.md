# Valve Effect Inference for V2 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V2 when the B-C comparison is EQUAL, based on fixed four-tank changes per comparison state.

## Possible Strategies
1. Confirm the B-C comparison is EQUAL (4 = 4 in this case).
2. Apply V2's fixed effect for EQUAL comparison: no change to B or C.
3. Since only V2 is active, tanks A, B, C, D remain unchanged.

## Retrieved Lessons
- **valve-effect-inference-abstract**: Valve effects are determined by comparison state (EQUAL, HIGH, LOW).
- **state-prediction-tk08-h20**: V2's EQUAL comparison results in no change to B or C.
- **state-prediction-tk08-h15**: V2's EQUAL comparison has no effect on B or C.

## Execution Checklist
- **Verify comparison**: Confirm B (4) equals C (4).
- **Apply V2 effect**: No changes to B or C.
- **Simultaneous changes**: A, B, C, D remain [6, 4, 4, 6].
- **Clamp negatives**: No negative values to adjust.

## Cautions
- Only V2 is active; other valves have no effect.
- Ensure the comparison state matches the given condition (EQUAL).
- If the comparison state changes, re-evaluate the effect.
- This skill assumes fixed four-tank changes per comparison; unresolved cases require further data.