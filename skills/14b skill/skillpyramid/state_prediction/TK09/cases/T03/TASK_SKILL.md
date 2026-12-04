# Valve State Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1/V2/V3) based on predefined delta rules for each valve-comparison state combination.

## Possible Strategies
1. Identify valve's connected tanks (V2 = B-C)
2. Compare levels to determine state (LOW = B < C)
3. Apply predefined delta changes for V2-LOW ([0, 0, 0, +1])
4. Clamp any negative results to 0

## Retrieved Lessons
- From valve-comparison-effect-determination: 
  - Compare assigned tanks (B vs C for V2)
  - Use LOW/EQUAL/HIGH states based on comparison
- From state-prediction-tk09-h20:
  - V2-LOW applies [0, 0, 0, +1] delta
- From state-prediction-tk09-h09:
  - Confirms V2-LOW pattern matches observed behavior

## Execution Checklist
1. Confirm valve assignment: V2 connects B and C
2. Validate comparison state: B (3) < C (5) → LOW
3. Apply delta changes:
   - A: 1 + 0 = 1
   - B: 3 + 0 = 3
   - C: 5 + 0 = 5
   - D: 8 + 1 = 9
4. Clamp negative values (none needed here)
5. Return final levels [1, 3, 5, 9]

## Cautions
- Only use deltas explicitly defined for V2-LOW state
- Ensure deltas apply to all four tanks simultaneously
- Negative levels must be clamped to 0 even if not shown in this example
- Do not assume deltas for untested states (EQUAL/HIGH for V2)

Current observations and environment feedback always override this skill.