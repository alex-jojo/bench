# Valve Action Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a valve (V1, V2, or V3) based on predefined delta rules for specific comparison states (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine comparison state (HIGH, EQUAL, LOW)
3. Apply valve-specific delta rules for the identified comparison state
4. Clamp any negative tank levels to 0

## Retrieved Lessons
- valve-comparison-effect-determination: Establishes comparison-based delta application patterns
- state-prediction-tk09-h10: Confirms V1 HIGH → [A0, B-1, C+1, D+1]
- state-prediction-tk09-h13: Validates V1 HIGH → [B-1, C+1, D+1]
- state-prediction-tk09-h09: Demonstrates V1 LOW → [B-1, C-1]

## Execution Checklist
1. Confirm valve assignment (V1: A-B)
2. Validate comparison state (A=9 > B=7 → HIGH)
3. Apply delta rule for V1 HIGH:
   - A: 9 → 9 (no change)
   - B: 7 → 7-1 = 6
   - C: 7 → 7+1 = 8
   - D: 8 → 8+1 = 9
4. Clamp all levels to ≥0 (no clamping needed here)
5. Return final levels [9, 6, 8, 9]

## Cautions
- Delta rules are specific to valve-comparison combinations
- Only apply rules explicitly observed in training data
- Do not assume symmetric rules for EQUAL/LOW states
- Negative levels must be clamped to 0

Current observations and environment feedback always override this skill.