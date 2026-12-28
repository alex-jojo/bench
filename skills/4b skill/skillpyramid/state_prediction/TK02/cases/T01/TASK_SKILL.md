# Valve V2 Equal State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 with a comparison case of EQUAL, based on fixed delta vectors derived from trajectory rules.

## Possible Strategies
1. Identify valve V2 and confirm the comparison case (EQUAL) between tanks B and C.
2. Retrieve the delta vector for V2-EQUAL from validated trajectory rules.
3. Apply the delta vector to the initial state [A, B, C, D] and clamp negative values to zero.

## Retrieved Lessons
- **V2 EQUAL**: Delta [0, 0, +1, 0] (from state-prediction-tk02-h02).
- **Comparison case mapping**: EQUAL between B and C (from state-prediction-tk02-h18).
- **Delta application**: Simultaneous updates to all tanks with zero-clamping (from state-prediction-tk02-h03).

## Execution Checklist
1. Confirm valve is V2 and comparison case is EQUAL (B = C).
2. Apply delta vector [0, 0, +1, 0] to initial levels [9, 2, 2, 1].
3. Clamp all resulting values to zero or higher.

## Cautions
- Delta vectors depend on trajectory-specific rules; always verify against provided rules.
- Conflicting rules in other trajectories (e.g., V2 HIGH) are not applicable here.
- Zero-clamping is mandatory for all tanks after delta application.

Current observations and environment feedback always override this skill.