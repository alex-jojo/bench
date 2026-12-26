# Valve Action Prediction for Trajectory TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve (V1, V2, or V3) based on predefined delta rules for comparison states between connected tanks, clamping negative values to zero.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Retrieve delta vector for the valve and comparison case (HIGH/EQUAL/LOW)
4. Apply delta vector to all four tanks simultaneously
5. Clamp any resulting negative values to zero

## Retrieved Lessons
- **valve-delta-application**: Core logic for applying delta vectors and clamping negatives
- **state-prediction-tk02-h10**: Shared application logic with tested delta rules for V1 (LOW → [1, 0, 0, 0])
- **state-prediction-tk02-h01**: Delta delegation pattern for V1 (LOW → [1, 0, 0, 0])

## Execution Checklist
1. Confirm valve is V1 (connected to A and B)
2. Validate comparison case is LOW (A < B)
3. Retrieve delta vector for V1-LOW: [1, 0, 0, 0]
4. Apply delta to all tanks:
   - A: 4 + 1 = 5
   - B: 8 + 0 = 8
   - C: 5 + 0 = 5
   - D: 6 + 0 = 6
5. Clamp any negative values to zero (not needed here)

## Cautions
- Requires access to valve-specific delta rules (assumed available)
- Assumes no concurrent valve operations
- Must handle zero-clamping explicitly even if not needed
- Delta rules are trajectory-specific and may vary between contexts

Current observations and environment feedback always override this skill.