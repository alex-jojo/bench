# Valve Action Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specific valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) and pre-defined delta vectors.

## Possible Strategies
1. Identify the valve (V1: A-B, V2: B-C, V3: C-D)
2. Compare the relevant tanks to determine the case (HIGH, EQUAL, LOW)
3. Retrieve the pre-defined delta vector for that valve and case
4. Apply the vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk09-h18**: V3 in HIGH (C > D) applies delta [0, 0, +1, 0] (confirmed in H18 step 6)
- From **state-prediction-tk09-h14**: V3 in HIGH (C > D) consistently increases C by 1 (confirmed in H14 steps 1,5,6)
- From **state-prediction-tk09-h04**: Negative values are clamped to zero (observed in step 1 where C decreased but remained non-negative)

## Execution Checklist
1. Confirm valve assignment:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
2. Determine comparison case:
   - HIGH: Left tank > Right tank
   - EQUAL: Left tank = Right tank
   - LOW: Left tank < Right tank
3. Retrieve delta vector:
   - For V3 in HIGH case: [0, 0, +1, 0]
4. Apply vector to all four tanks:
   - A: 2 + 0 = 2
   - B: 1 + 0 = 1
   - C: 10 + 1 = 11
   - D: 3 + 0 = 3
5. Clamp values to zero if negative (not needed here)

## Cautions
- Delta vectors are valve-specific and case-specific (V3 in HIGH ≠ V3 in LOW)
- All tank updates happen simultaneously (no sequential updates)
- Negative values must be clamped to zero explicitly
- This skill assumes a single valve opens exactly once, with no concurrent operations

Current observations and environment feedback always override this skill.