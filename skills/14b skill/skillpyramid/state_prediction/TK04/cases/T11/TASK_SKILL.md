# Valve Action Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve (V1, V2, or V3) based on predefined delta rules for each valve-comparison case combination.

## Possible Strategies
1. Identify the specified valve (V3 in this case)
2. Determine the comparison case between the valve's assigned tanks (C and D for V3)
3. Retrieve the delta vector for the valve and comparison case from a rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- Valve-action-delta-rules-abstraction provides the general framework for applying delta vectors based on valve-comparison cases
- state-prediction-tk04-h06 shows that V3 in HIGH (C > D) causes [0, -1, 0, +1] changes
- state-prediction-tk04-h20 confirms V3 in HIGH has [0, -1, 0, +1] changes
- state-prediction-tk04-h08 indicates V3 in LOW (C < D) causes [0, +1, 0, -1] changes
- state-prediction-tk04-h07 shows V3 in HIGH (C > D) has [0, -1, 0, +1] changes

## Execution Checklist
1. Confirm the specified valve is V3 (assigned to tanks C and D)
2. Check the comparison case between C and D:
   - Before state: [9, 5, 4, 4] → C=4, D=4 → EQUAL
3. Retrieve delta vector for V3 in EQUAL case:
   - No explicit rule found in training data for V3 in EQUAL case
   - Default assumption: No change ([0, 0, 0, 0]) if no rule exists
4. Apply delta to all tanks:
   - A: 9 + 0 = 9
   - B: 5 + 0 = 5
   - C: 4 + 0 = 4
   - D: 4 + 0 = 4
5. Clamp values to zero if negative (not needed here)

## Cautions
- No explicit rule exists for V3 in EQUAL case in the provided training data
- Default assumption of zero change may not reflect actual system behavior
- If rule table is available, use it to find the correct delta vector for V3 in EQUAL case
- Negative tank levels are clamped to zero as required

Current observations and environment feedback always override this skill.