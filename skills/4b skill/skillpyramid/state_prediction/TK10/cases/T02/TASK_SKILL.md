# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specific valve based on predefined delta rules and comparison cases.

## Possible Strategies
1. Identify the active valve (V2 in this case)
2. Determine the comparison case (HIGH for B > C)
3. Retrieve the delta vector for V2 in HIGH case from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- V2 (B/C) HIGH case delta vector is [1, -1, 0, -1] (from state-prediction-tk10-h04)
- Delta vectors apply simultaneously to all tanks even if only two are directly connected to the valve
- Values must be clamped to zero if negative

## Execution Checklist
- Identify valve V2 (assigned to B and C)
- Compare B (8) and C (4): B > C → HIGH case
- Apply delta vector [1, -1, 0, -1] to initial levels [6, 8, 4, 5]
- Calculate new levels:
  A: 6 + 1 = 7
  B: 8 - 1 = 7
  C: 4 + 0 = 4
  D: 5 - 1 = 4
- All values are non-negative, no clamping needed

## Cautions
- Assumes consistent delta rules across all valves and comparison cases
- May fail if rule tables are incomplete or inconsistent
- Current observations and environment feedback always override this skill