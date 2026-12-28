# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the current water levels and comparison case.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3).
2. Determine the comparison case between the assigned tanks.
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Valve V1 (A & B)**: For EQUAL comparison case, the delta vector is [0, 0, 0, 0] (no change).
- **Valve V2 (B & C)**: For EQUAL comparison case, the delta vector is [0, 0, 0, 0] (no change).
- **Valve V3 (C & D)**: For EQUAL comparison case, the delta vector is [0, 0, 0, 0] (no change).

## Execution Checklist
- **Identify Valve**: Confirm the active valve is V1.
- **Determine Comparison Case**: Compare tanks A and B (since V1 is assigned to A and B). The levels are [9, 9], so the comparison is EQUAL.
- **Retrieve Delta Vector**: For V1 and EQUAL case, the delta vector is [0, 0, 0, 0].
- **Apply Delta Vector**: 
  - New A = max(0, 9 + 0) = 9
  - New B = max(0, 9 + 0) = 9
  - New C = max(0, 5 + 0) = 5
  - New D = max(0, 3 + 0) = 3

## Cautions
- Assumes the rule table is consistent and provides delta vectors for all comparison cases.
- If the comparison case is not explicitly defined in the rule table, use [0, 0, 0, 0] as a default.
- Current observations and environment feedback always override this skill.