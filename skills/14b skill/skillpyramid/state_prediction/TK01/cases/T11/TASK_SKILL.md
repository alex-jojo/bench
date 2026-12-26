# Valve Action State Prediction for V2 HIGH Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening valve V2 when the comparison case is HIGH (B > C)

## Possible Strategies
Apply the observed delta vector [0, +1, 0, +1] for V2 in HIGH case, as documented in trajectory H14, to the starting levels [2, 6, 5, 9]

## Retrieved Lessons
- From state-prediction-tk01-h14: V2 in HIGH case (B > C) increases B and D by 1 (delta [0, +1, 0, +1])
- From state-prediction-tk01-h15: V2 in LOW case decreases B, increases C, decreases D (delta [0, -1, +1, -1])
- From state-prediction-tk01-h17: V2 in LOW case decreases B, increases C (delta [0, -1, +1, 0])

## Execution Checklist
1. Confirm valve is V2 and comparison case is HIGH (B > C)
2. Apply delta vector [0, +1, 0, +1] to starting levels [2, 6, 5, 9]
   - A: 2 + 0 = 2
   - B: 6 + 1 = 7
   - C: 5 + 0 = 5
   - D: 9 + 1 = 10
3. Clamp any negative values to 0 (not needed in this case)
4. Verify resulting levels [2, 7, 5, 10] match observed pattern from H14

## Cautions
- This solution assumes the observed delta from H14 is the correct rule for V2 in HIGH case
- No data exists for V2 in EQUAL or LOW cases in this specific context
- If environment feedback contradicts this prediction, re-evaluate using additional testing

Current observations and environment feedback always override this skill.