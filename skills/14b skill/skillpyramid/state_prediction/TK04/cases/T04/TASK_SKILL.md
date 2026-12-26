# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) between connected tanks and predefined delta vectors.

## Possible Strategies
1. Identify valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison case (HIGH, EQUAL, LOW) from initial levels
3. Apply valve-specific delta vector for that comparison case
4. Clamp negative values to zero after simultaneous update

## Retrieved Lessons
- From *valve-action-delta-rules-abstraction*: General framework for delta application with non-negative clamping
- From *state-prediction-tk04-h06*: V2 LOW increases D by 1 ([0, 0, 0, +1])
- From *state-prediction-tk04-h20*: Confirms V2 LOW pattern with D increment

## Execution Checklist
1. Confirm valve is V2 and comparison is LOW (B < C)
2. Apply delta vector [0, 0, 0, +1] to all tanks
3. Calculate new levels: 
   - A: 9 + 0 = 9
   - B: 5 + 0 = 5
   - C: 8 + 0 = 8
   - D: 1 + 1 = 2
4. Verify all values ≥ 0

## Cautions
- Only applies to V2 in LOW (B < C) case
- Assumes no other environmental factors affect levels
- Delta rules are specific to observed cases; untested scenarios require additional validation

Current observations and environment feedback always override this skill.