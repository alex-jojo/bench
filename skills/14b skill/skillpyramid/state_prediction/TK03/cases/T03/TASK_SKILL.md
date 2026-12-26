# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specified valve (V1, V2, or V3) based on the initial levels and the comparison state between connected tanks.

## Possible Strategies
Apply valve-specific delta vectors based on pre-defined rules for tank comparisons. For V1 (A-B), EQUAL comparison triggers a known delta pattern from observed trajectories.

## Retrieved Lessons
- **state-prediction-tk03-h02** confirms that when V1 is opened and A = B, the delta is [A+1, B-1, C=0, D=0].
- **state-prediction-tk03-h12** (and others) suggest potential variations, but the most consistent rule comes from h02's observed trajectory.

## Execution Checklist
1. Confirm the valve action (V1) and comparison state (EQUAL).
2. Apply the delta vector [1, -1, 0, 0] to the initial levels [9, 9, 9, 6].
3. Clamp any negative values to zero (not needed here).
4. Final levels: [10, 8, 9, 6].

## Cautions
- Conflicting rules exist in retrieved skills (e.g., some suggest C changes). Use the most consistently validated rule (h02).
- Ensure all updates are applied simultaneously.
- Negative levels are clamped to zero.

Current observations and environment feedback always override this skill.