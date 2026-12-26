# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after valve operations based on comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve (V1, V2, V3) and its assigned tanks
2. Compare the relevant tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the pre-defined delta vector for that valve/comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **state-prediction-tk09-h13** confirms V1 (A-B) in HIGH case uses delta [0, -1, +1, +1] (e.g., [8,6,3,3] → [8,5,4,4])
- **state-prediction-tk09-h08** validates V1 (A-B) in HIGH case decreases B by 1 and increases C/D by 1
- **state-prediction-tk09-h18** shows V1 in LOW case decreases B by 1 (but not relevant for HIGH)
- All retrieved skills agree that V1 affects B, C, D when A > B (HIGH)

## Execution Checklist
1. Confirm valve assignment:
   - V1: A-B
   - V2: B-C
   - V3: C-D

2. Determine comparison case:
   - For V1: Compare A vs B
   - HIGH: A > B
   - EQUAL: A = B
   - LOW: A < B

3. Apply delta vector:
   - For V1 in HIGH: [0, -1, +1, +1]
   - Example: [9,7,7,8] → [9,6,8,9]

4. Clamp negative values to zero:
   - No clamping needed in this case

## Cautions
- Delta vectors for untested comparison cases (e.g., V1 in EQUAL) are unknown
- Assumes no concurrent valve operations
- Requires accurate initial state observation
- Rules may vary between different trajectories (H13, H08, etc.)

Current observations and environment feedback always override this skill.