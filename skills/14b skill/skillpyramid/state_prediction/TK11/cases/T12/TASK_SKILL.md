# Valve Action Prediction for TK11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water levels after opening a single valve (V1, V2, or V3) based on predefined delta vectors for specific comparison cases (HIGH, LOW, EQUAL).

## Possible Strategies
Apply the valve-specific delta vector for the determined comparison case, then clamp any negative tank levels to zero. The delta vectors are derived from observed trajectories where:
- V3 (C-D comparison) in HIGH case uses Δ = [0, -1, -1, 0]

## Retrieved Lessons
- valve-comparison-delta-application: Provides the pattern for applying delta vectors and clamping negative values
- state-prediction-tk11-h01: Confirms V3 HIGH case uses Δ = [0, -1, -1, 0]
- state-prediction-tk11-h06: Validates V3 HIGH case behavior with observed examples

## Execution Checklist
1. Identify valve action (V3) and its connected tanks (C and D)
2. Compare connected tanks (C=10, D=7) → HIGH case
3. Retrieve delta vector for V3-HIGH: [0, -1, -1, 0]
4. Apply delta to all tanks:
   - A: 9 + 0 = 9
   - B: 0 - 1 = -1 → clamp to 0
   - C: 10 - 1 = 9
   - D: 7 + 0 = 7
5. Confirm all levels are non-negative

## Cautions
- Only applies to observed cases (V3-HIGH in this scenario)
- Does not handle unobserved cases (V3-EQUAL, V3-LOW)
- Assumes no concurrent valve operations
- Requires accurate delta vectors for each valve-comparison pair

Current observations and environment feedback always override this skill.