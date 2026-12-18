# Valve Delta Prediction Based on Comparison Cases

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies deterministic delta vectors to all four tanks (A, B, C, D) when a valve is opened, based on the comparison case of its connected tanks. This pattern is shared across all lower-level skills.

## Possible Strategies
1. Identify the valve (V3) and its connected tanks (C and D).
2. Compare the connected tanks (C and D) to determine the case (EQUAL).
3. Retrieve the delta vector for V3's EQUAL case from the rule table.
4. Apply the delta vector to all four tanks simultaneously with zero-clamping.

## Retrieved Lessons
- **Valve V3 (C-D) EQUAL case delta**: [-1, -1, +1, 0] (from state-prediction-tk09-h20)
- **Clamping rule**: Negative values are set to 0.
- **Fixed deltas**: The delta vector is fixed per valve-comparison pair.

## Execution Checklist
- Confirm valve is V3.
- Verify comparison case is EQUAL (C=1, D=1).
- Apply delta [-1, -1, +1, 0] to all tanks.
- Clamp values to ≥0.

## Cautions
- Requires access to valve delta rules.
- Assumes comparison case is valid for the valve's connected tanks.
- No partial application of deltas.

Current observations and environment feedback always override this skill.