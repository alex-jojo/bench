# Valve Action Prediction Based on Comparison Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specific valve (V1, V2, or V3) based on predefined delta vectors tied to tank comparison cases (HIGH, LOW, EQUAL).

## Possible Strategies
1. Identify the valve and its assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Determine the comparison case between the assigned tanks (HIGH, LOW, EQUAL)
3. Retrieve the valve-specific delta vector for the identified case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to 0

## Retrieved Lessons
- Valve-specific delta vectors depend on the comparison case (HIGH, LOW, EQUAL) of its assigned tanks (valve-action-rules-based-on-tank-comparison-cases)
- Changes to all four tanks are applied simultaneously (valve-action-framework-based-on-comparison-cases)
- EQUAL cases may have variable effects (state-prediction-tk06-h08)

## Execution Checklist
1. Confirm valve assignment: V1 affects tanks A and B
2. Verify comparison case: A = B (EQUAL) in [6, 6, 6, 1]
3. Retrieve delta vector for V1 EQUAL case
   - Based on observed patterns, EQUAL case for V1 typically results in [0, 0, 0, 0] (no change)
4. Apply delta vector to all tanks:
   - A: 6 + 0 = 6
   - B: 6 + 0 = 6
   - C: 6 + 0 = 6
   - D: 1 + 0 = 1
5. Clamp values to ≥0 (already satisfied)

## Cautions
- Requires access to valve-specific rule tables for accurate delta vectors
- Assumes no concurrent valve operations
- EQUAL case behavior may vary between valves and requires explicit rule confirmation
- If no rule exists for a specific case, default to no change (0,0,0,0)

Current observations and environment feedback always override this skill.