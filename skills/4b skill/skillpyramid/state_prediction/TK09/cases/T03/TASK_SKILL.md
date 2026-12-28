# State Prediction for Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water tank levels after opening a single valve based on pre-defined comparison rules and delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the assigned tanks before opening the valve
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously

## Retrieved Lessons
- Comparison cases (HIGH, EQUAL, LOW) determine delta vectors
- Delta vectors affect all four tanks simultaneously
- Resulting levels are clamped to zero if negative

## Execution Checklist
1. Validate valve specification matches the action parameter
2. Identify assigned tanks for the valve:
   - V1: A and B
   - V2: B and C
   - V3: C and D
3. Compare the assigned tanks:
   - HIGH if left > right
   - EQUAL if left == right
   - LOW if left < right
4. Retrieve delta vector from rules[action][comparison_case]
5. Apply delta to all four tanks:
   next_state[i] = max(0, before[i] + delta[i])

## Cautions
- Assumes consistent rule tables across instances
- May require adjustment for different valve configurations
- Current observations and environment feedback always override this skill