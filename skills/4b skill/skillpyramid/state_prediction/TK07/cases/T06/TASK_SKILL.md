# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on pre-defined delta vectors tied to valve-comparison rules.

## Possible Strategies
1. Identify the specified valve (V1: A/B, V2: B/C, V3: C/D)
2. Determine comparison case (HIGH, EQUAL, LOW) between the valve's assigned tanks
3. Retrieve delta vector for the valve and comparison case from established rules
4. Apply delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- Delta vectors for V2 (B/C) in LOW comparison case: [0, +1, -1, 0] (from state-prediction-tk07-h11 and state-prediction-tk07-h15)
- Delta vectors apply to all four tanks even when valves are assigned to only two tanks
- Zero clamping is enforced after applying deltas
- Comparison between assigned tanks determines the delta vector

## Execution Checklist
1. Identify valve as V2 (B/C)
2. Compare B (3) and C (6) → LOW (B < C)
3. Retrieve delta vector for V2 LOW: [0, +1, -1, 0]
4. Apply delta to all tanks:
   - A: 4 + 0 = 4
   - B: 3 + 1 = 4
   - C: 6 - 1 = 5
   - D: 4 + 0 = 4
5. Clamp all values to zero (no negatives present)

## Cautions
- Delta vectors must be -1, 0, or +1 for each tank
- Zero clamping must be applied to all tanks
- Only the specified valve is active; others are inactive
- Conflicting delta vectors in different retrieved skills suggest the need for further validation
- Current observations and environment feedback always override this skill