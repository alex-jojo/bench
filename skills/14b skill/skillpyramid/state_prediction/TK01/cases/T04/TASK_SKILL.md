# Valve Effect Prediction for V1 (HIGH Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening valve V1 when the comparison between tanks A and B is HIGH (A > B).

## Possible Strategies
Apply the predefined delta pattern for V1 in HIGH comparison state, which increases A and C by 1 while leaving B and D unchanged, as observed in multiple trajectories (H03, H20).

## Retrieved Lessons
- **valve-action-abstraction-tk01** establishes that valves have fixed delta patterns based on comparison states.
- **state-prediction-tk01-h03** confirms for V1 (HIGH): [A:+1, B:0, C:+1, D:0].
- **state-prediction-tk01-h20** corroborates the same delta pattern for V1 when A is HIGH compared to B.

## Execution Checklist
1. Confirm the comparison state is HIGH (A > B)
2. Apply the delta [A:+1, B:0, C:+1, D:0] to the initial levels
3. Clamp any negative values to zero (not needed in this case)
4. Return the updated levels [A', B', C', D']

## Cautions
- This pattern is derived from observed trajectories and may not generalize to all environments.
- Only applies to V1 with HIGH comparison (A > B); other comparison states require different rules.
- Assumes no concurrent valve operations; only V1 is activated.

Current observations and environment feedback always override this skill.