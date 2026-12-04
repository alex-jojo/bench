# Valve Action Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening valve V1, using comparison state (HIGH/LOW/EQUAL) between connected tanks A and B

## Possible Strategies
1. Use valve-comparison-logic to determine the state of connected tanks (A vs B)
2. Apply V1-specific change rules based on comparison state
3. Clamp any negative values to zero

## Retrieved Lessons
- valve-comparison-logic establishes HIGH/LOW/EQUAL state for connected tanks
- state-prediction-tk08-h15 confirms V1 LOW case decreases B by 1 and increases D by 1
- state-prediction-tk08-h08 confirms V1 LOW case modifies B and D only
- state-prediction-tk08-h11 confirms V1 LOW case modifies B and D only

## Execution Checklist
1. Verify comparison state is LOW (A < B)
2. Apply V1 LOW rule: 
   - B = B - 1
   - D = D + 1
   - A and C remain unchanged
3. Clamp values: Ensure no tank level falls below zero
4. Return final levels [A, B, C, D]

## Cautions
- Only B and D are modified for V1 LOW case
- A and C remain unchanged
- Ensure no negative values after adjustment
- Rules are specific to V1 and may differ for other valves

Current observations and environment feedback always override this skill.