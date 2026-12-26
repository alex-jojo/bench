# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specified valve (V1, V2, V3) based on predefined delta rules for tank comparisons (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve and its connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the case (HIGH, EQUAL, LOW)
3. Apply the predefined delta vector for the valve and comparison case
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- **valve-action-state-prediction**: General framework for valve action state prediction
- **state-prediction-tk03-h07**: V3 in HIGH case decreases C by 1 (e.g., [9,8,7,3] → [9,8,6,3])
- **state-prediction-tk03-h02**: V3 in HIGH case decreases C by 1 (e.g., [5,2,5,4] → [5,2,4,4])
- **state-prediction-tk03-h13**: V3 in HIGH case decreases C by 1 (e.g., [4,2,6,7] → [4,2,5,7])

## Execution Checklist
1. Confirm valve is V3 (connected to C and D)
2. Check comparison case: C (6) > D (3) = HIGH
3. Apply delta vector for V3-HIGH: [0, 0, -1, 0]
   - A: 4 + 0 = 4
   - B: 9 + 0 = 9
   - C: 6 + (-1) = 5
   - D: 3 + 0 = 3
4. Clamp values: All results ≥ 0, no changes needed

## Cautions
- Requires access to valve-specific delta rules (not explicitly provided in this task)
- Assumes no other simultaneous valve actions
- Negative levels are clamped to zero (not needed in this case)

Current observations and environment feedback always override this skill.