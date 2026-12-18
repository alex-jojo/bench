# Valve Delta Prediction for V3 LOW

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening valve V3 with LOW comparison between tanks C and D.

## Possible Strategies
1. Identify valve V3 and confirm comparison_case is LOW (C < D)
2. Apply delta vector [-1, 0, -1, +1] from rules for V3-LOW
3. Calculate new levels with max(0, before + delta)

## Retrieved Lessons
- V3 LOW delta vector: [-1, 0, -1, +1] (from valve-delta-vectors-for-comparison-cases)
- All four tanks receive delta updates simultaneously
- Clamp values to ≥0 if negative

## Execution Checklist
- Verify valve is V3
- Confirm comparison_case is LOW (C < D)
- Apply delta vector [-1, 0, -1, +1] to [A, B, C, D]
- Calculate: 
  A = max(0, 5 + (-1)) = 4
  B = max(0, 3 + 0) = 3
  C = max(0, 3 + (-1)) = 2
  D = max(0, 7 + 1) = 8

## Cautions
- Delta vector affects all tanks even if not directly connected to V3
- No negative values in this case, so no clamping needed
- Only valid for V3-LOW comparison case

Current observations and environment feedback always override this skill.