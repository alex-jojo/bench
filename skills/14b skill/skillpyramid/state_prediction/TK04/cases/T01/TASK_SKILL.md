# Valve Action Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a single valve (V1, V2, or V3) based on tank comparison states (HIGH, EQUAL, LOW) and predefined delta vectors.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Determine comparison case from before state (HIGH, EQUAL, LOW)
3. Retrieve delta vector from observed patterns in retrieved skills
4. Apply delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From "valve-action-delta-rules-abstraction": 
  - Use predefined delta vectors for valve-comparison pairs
  - Apply changes simultaneously to all tanks
  - Clamp negative values to zero
- From "state-prediction-tk04-h20": 
  - V1 (A-B) LOW → [0, +1, 0, 0]
- From "state-prediction-tk04-h06": 
  - V1 (A-B) HIGH → [+1, 0, -1, +1]
- From "state-prediction-tk04-h07": 
  - V1 (A-B) HIGH → [+1, 0, -1, +1]
  - V2 (B-C) HIGH → [+1, -1, +1, 0]
  - V3 (C-D) HIGH → [0, -1, 0, +1]

## Execution Checklist
1. Confirm valve assignment (V1: A-B)
2. Verify comparison case (A=2 < B=10 → LOW)
3. Apply delta vector [0, +1, 0, 0] from retrieved skill "state-prediction-tk04-h20"
4. Calculate new levels:
   - A: 2 + 0 = 2
   - B: 10 + 1 = 11
   - C: 0 + 0 = 0
   - D: 8 + 0 = 8
5. Clamp values (all ≥ 0)
6. Output final levels [2, 11, 0, 8]

## Cautions
- Only applies to V1 in LOW comparison case (A < B)
- No evidence for V1 in HIGH or EQUAL cases
- Delta vectors may vary between different trajectories
- Negative levels are clamped to zero

Current observations and environment feedback always override this skill.