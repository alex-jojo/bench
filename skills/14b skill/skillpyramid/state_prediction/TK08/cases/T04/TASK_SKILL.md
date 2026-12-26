# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Physics-based state prediction for water tank levels after valve operation

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison case (HIGH, EQUAL, LOW) from initial state
3. Apply pre-defined delta vector for valve/comparison pair
4. Compute new levels with zero-flooring

## Retrieved Lessons
- From state-prediction-tk08-h15: V3 LOW (C < D) applies delta [-1, 0, -1, +1]
- From state-prediction-tk08-h09: Confirmed V3 LOW case decreases A and C, increases D
- From state-prediction-tk08-h04: Consistent delta [-1, 0, -1, +1] for V3 LOW

## Execution Checklist
1. Confirm valve is V3 (assigned to C-D)
2. Verify comparison is LOW (C < D: 3 < 7)
3. Apply delta vector [-1, 0, -1, +1] to [A, B, C, D]
   - A: 5 - 1 = 4
   - B: 3 + 0 = 3
   - C: 3 - 1 = 2
   - D: 7 + 1 = 8
4. Clamp any negative values to 0 (not needed here)

## Cautions
- Only applicable for V3 with C < D comparison
- Assumes no concurrent valve operations
- Requires accurate initial state observation
- Unobserved cases (e.g., V3 HIGH/EQUAL) remain speculative

Current observations and environment feedback always override this skill.