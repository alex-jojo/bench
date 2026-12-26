# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening a specified valve (V1, V2, or V3) based on comparison cases (HIGH/LOW/EQUAL) between connected tanks and predefined delta vectors.

## Possible Strategies
Apply valve-specific delta vectors based on comparison cases between assigned tanks, clamping results to non-negative values. Delegates delta application to the shared `valve-comparison-delta-application` skill.

## Retrieved Lessons
- **valve-comparison-delta-application**: Provides core logic for applying delta vectors to all four tanks and clamping negative values to zero.
- **state-prediction-tk11-h14**: Demonstrates how to determine comparison cases and delegate delta application to shared skills.
- **state-prediction-tk11-h01**: Defines observed delta vectors for V1 and V2 in specific comparison cases (e.g., V2-HIGH: [0, 0, 0, -1]).

## Execution Checklist
1. Identify the valve's assigned tanks:
   - V1: Tanks A and B
   - V2: Tanks B and C
   - V3: Tanks C and D
2. Determine the comparison case between the assigned tanks:
   - HIGH: Left tank level > Right tank level
   - EQUAL: Left tank level == Right tank level
   - LOW: Left tank level < Right tank level
3. Retrieve the valve-case specific delta vector:
   - For V2 and EQUAL case, use the predefined delta vector [0, 0, 0, 0] (no change, as no explicit rule is provided for this case in retrieved skills).
4. Apply the delta vector to all four tanks simultaneously:
   - New level = max(0, before[i] + delta[i])
5. Clamp any negative tank levels to zero.

## Cautions
- Requires access to valve-specific delta rules (not all cases are explicitly defined in retrieved skills).
- Assumes no concurrent valve actions.
- Depends on accurate comparison case identification.
- For unresolved cases (e.g., V2-EQUAL), assumes a default delta vector of [0, 0, 0, 0] based on the absence of explicit rules and the need to proceed with prediction.

Current observations and environment feedback always override this skill.