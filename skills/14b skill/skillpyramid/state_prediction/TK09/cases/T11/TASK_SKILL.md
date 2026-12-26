# Valve Action Prediction for TK09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes after opening a valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) between assigned tanks.

## Possible Strategies
1. Identify the valve (V1: A-B, V2: B-C, V3: C-D)
2. Compare the relevant tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the pre-defined delta vector for the valve and comparison case
4. Apply the delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From **state-prediction-tk09-h07**: When V1 is opened and A=B (EQUAL), the delta is [0, 0, -1, 0] (C decreases by 1).
- From **state-prediction-tk09-h18**: V1 in LOW (A < B) decreases B by 1.
- From **state-prediction-tk09-h13**: V1 in HIGH (A > B) changes B, C, and D.
- From **state-prediction-tk09-h09**: V1 in LOW (A < B) decreases B and C.

## Execution Checklist
1. Confirm the valve (V1) and its assigned tanks (A and B)
2. Check the comparison case for A and B:
   - A = 8, B = 8 → EQUAL
3. Retrieve the delta for V1 in EQUAL case:
   - Based on **state-prediction-tk09-h07**, delta = [0, 0, -1, 0]
4. Apply delta to all tanks:
   - A: 8 + 0 = 8
   - B: 8 + 0 = 8
   - C: 2 + (-1) = 1
   - D: 5 + 0 = 5
5. Clamp any negative values to zero (none needed here)

## Cautions
- No explicit rule exists for V1 in EQUAL case in all retrieved skills, but **state-prediction-tk09-h07** provides a consistent example.
- If no rule exists for a specific valve/comparison case, the skill cannot be applied without further data.
- Always apply changes to all tanks simultaneously as per the benchmark rules.

Current observations and environment feedback always override this skill.