# Valve State Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) using predefined comparison-based rules from trajectory evidence.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine LOW/EQUAL/HIGH state
3. Apply predefined delta changes from trajectory-specific rules
4. Clamp negative values to 0

## Retrieved Lessons
- valve-comparison-effect-determination: Provides reusable logic for comparing tank levels and applying delta changes
- state-prediction-tk09-h09: Observed that V1 in LOW (A < B) decreases B and C by 1
- state-prediction-tk09-h20: Shows V1 in HIGH increases C and D by 1, but no evidence for LOW
- state-prediction-tk09-h13: Confirms V1 in HIGH changes but lacks LOW/EQUAL rules

## Execution Checklist
1. Validate valve assignment matches current action (V1: A-B)
2. Confirm comparison state (LOW: A < B) matches given "before" levels [3,6,2,3]
3. Apply observed rule from state-prediction-tk09-h09 for V1 in LOW:
   - B = B - 1 (6 → 5)
   - C = C - 1 (2 → 1)
   - A and D remain unchanged
4. Clamp any negative values to 0 (not needed here)
5. Return updated levels [3, 5, 1, 3]

## Cautions
- V1 rules for LOW/EQUAL states are less well-documented than HIGH
- Different trajectories may have conflicting rules for the same valve/comparison state
- Always verify against the most recent trajectory evidence when multiple rules exist
- Negative clamping must be explicitly checked even if not needed in this case

Current observations and environment feedback always override this skill.