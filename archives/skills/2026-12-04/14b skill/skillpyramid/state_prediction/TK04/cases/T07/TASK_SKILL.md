# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final water levels in four tanks after opening a specific valve, using tank comparison states (HIGH/LOW/EQUAL) and predefined delta patterns.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the state (HIGH/LOW/EQUAL)
3. Apply the valve-specific delta pattern for that state
4. Clamp any negative levels to zero

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Core logic for comparing connected tanks (e.g., V2: B vs C)
- **state-prediction-tk04-h18**: Shows V2 HIGH applies [A+1, B-1, C+1, D 0] (e.g., [12,7,6,7] → [13,6,7,7])
- **state-prediction-tk04-h04**: Emphasizes clamping negative levels to zero after applying deltas

## Execution Checklist
1. Confirm the valve action (V2 in this case)
2. Identify connected tanks (B and C for V2)
3. Compare B (9) and C (1) → HIGH (left > right)
4. Apply V2 HIGH delta from h18: A+1, B-1, C+1, D unchanged
   - A: 7 +1 = 8
   - B: 9 -1 = 8
   - C: 1 +1 = 2
   - D: 8 (no change)
5. Clamp any negative values to zero (none needed here)

## Cautions
- Delta patterns are fixed per valve/comparison state but not explicitly provided in context; must rely on implicit rules from retrieved skills
- Only the specified valve (V2) is active; other valves remain closed
- Negative levels must be clamped to zero after applying changes

Current observations and environment feedback always override this skill.