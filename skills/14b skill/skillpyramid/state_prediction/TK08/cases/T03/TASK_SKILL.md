# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. Identify the specified valve and its assigned tank pair
2. Determine the comparison case (HIGH, EQUAL, LOW) for the assigned tanks
3. Retrieve the corresponding delta vector from valve-specific rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From state-prediction-tk08-h03: When V2 is opened and B=C (EQUAL), the change vector is [-1, -1, 0, 0] (A-1, B-1, C-0, D-0)
- From state-prediction-tk08-h16: Confirmed that V2 EQUAL case uses the same delta vector as observed in trajectory H03
- From state-prediction-tk08-h09: Observed that V2 operations follow consistent delta patterns when comparison cases are known

## Execution Checklist
1. Confirm valve assignment: V2 affects tanks B and C
2. Verify comparison case: B=1 and C=1 → EQUAL
3. Apply delta vector for V2 EQUAL case: [-1, -1, 0, 0]
4. Calculate new levels:
   - A: 4 + (-1) = 3
   - B: 1 + (-1) = 0
   - C: 1 + 0 = 1
   - D: 9 + 0 = 9
5. Clamp any negative values (B=0 is valid)

## Cautions
- No direct evidence for V2 EQUAL case in some trajectories, but multiple sources confirm the [-1, -1, 0, 0] delta
- Assume simultaneous application of delta vector to all tanks
- Clamp negative values to zero as per rules
- Do not assume rules for untested comparison cases (e.g., V2 HIGH or LOW)

Current observations and environment feedback always override this skill.