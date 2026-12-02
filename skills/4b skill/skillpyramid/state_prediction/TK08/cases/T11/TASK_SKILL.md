# Valve Effect Inference for V1 with HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V1 when the A-B comparison is HIGH, based on fixed four-tank changes per comparison state.

## Possible Strategies
1. Identify the comparison state (HIGH) between A and B.
2. Apply V1's predefined four-tank change for HIGH (A > B): B increases by 1, A remains unchanged.
3. Clamp all tank levels to non-negative values.

## Retrieved Lessons
- **V1 HIGH**: B increases by 1 (from "state-prediction-tk08-h20").
- **Simultaneous changes**: All tank modifications occur at once (from "valve-effect-inference-abstract").
- **Clamping**: Negative values are set to zero (from "valve-effect-inference-abstract").

## Execution Checklist
- **Current levels**: [7, 5, 7, 6]
- **Comparison**: A (7) > B (5) → HIGH
- **Apply V1 effect**: B increases by 1 → B = 5 + 1 = 6
- **Final levels**: [7, 6, 7, 6] (C and D unchanged)

## Cautions
- Assumes fixed valve rules; exact changes depend on benchmark-specific definitions not provided in context.
- No other tanks are modified for V1's HIGH case.
- Clamping is not needed here as all values remain non-negative.