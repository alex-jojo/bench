# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a specified valve based on comparison cases and fixed delta vectors.

## Possible Strategies
1. Identify the specified valve and its assigned tanks
2. Determine the comparison case (HIGH, EQUAL, LOW) between assigned tanks
3. Retrieve the pre-defined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk08-h03: When V2 is opened and B=C (EQUAL), the delta vector is [-1, -1, 0, 0] (e.g., [4,7,7,10] → [3,6,7,10]).
- From state-prediction-tk08-h16: Confirmed that V2 EQUAL case applies [-1, -1, 0, 0] to tanks A, B, C, D.
- From state-prediction-tk08-h15: Valve-specific rules require checking comparison state before applying deltas.

## Execution Checklist
1. Confirm valve assignment: V2 operates on tanks B and C
2. Evaluate comparison case: B=4, C=4 → EQUAL
3. Retrieve delta vector for V2 EQUAL: [-1, -1, 0, 0]
4. Apply deltas to all tanks:
   - A: 6 - 1 = 5
   - B: 4 - 1 = 3
   - C: 4 + 0 = 4
   - D: 6 + 0 = 6
5. Clamp values: All results are non-negative

## Cautions
- Assumes fixed delta patterns for all comparison cases (not all are explicitly tested in retrieved skills)
- Requires access to valve-specific rule tables for accurate delta selection
- Must explicitly handle zero-clamping for any tank level that would go below zero

Current observations and environment feedback always override this skill.