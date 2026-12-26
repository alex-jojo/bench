# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water tank levels after opening a valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, LOW, EQUAL) between the assigned tanks
3. Retrieve the corresponding delta vector from observed rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk08-h15: V1 LOW case uses delta [0, -1, 0, +1] (B decreases, D increases)
- From state-prediction-tk08-h01: Confirmed V1 LOW delta [0, -1, 0, +1] with example [3,4,4,5] → [3,3,4,6]
- From state-prediction-tk08-h20: Observed V1 LOW pattern [0, -1, 0, +1] in multiple steps

## Execution Checklist
1. Confirm valve assignment: V1 operates on tanks A and B
2. Verify comparison case: A=1, B=6 → A < B (LOW)
3. Apply delta vector [0, -1, 0, +1] from rules:
   - A: 1 + 0 = 1
   - B: 6 + (-1) = 5
   - C: 7 + 0 = 7
   - D: 10 + 1 = 11
4. Clamp negative values (not needed here)
5. Return final state [1, 5, 7, 11]

## Cautions
- Only applies to observed comparison cases (LOW for V1 in this instance)
- Unobserved cases (EQUAL, HIGH for V1) require different delta vectors
- Always verify against the rule table for the specific valve and comparison case
- Negative values must be explicitly clamped to zero

Current observations and environment feedback always override this skill.