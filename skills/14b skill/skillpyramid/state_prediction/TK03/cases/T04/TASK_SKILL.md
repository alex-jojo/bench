# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes in tanks A-D after opening a single valve (V1, V2, or V3), based on predefined delta rules and the comparison state between connected tanks.

## Possible Strategies
1. Identify the valve and its connected tank pair (V2 connects B and C)
2. Determine the comparison case (LOW indicates B < C)
3. Apply the predefined delta vector for V2 in the LOW case
4. Clamp any negative levels to zero

## Retrieved Lessons
- From `state-prediction-tk03-h01`: For V2 in LOW (B < C) case, apply delta [-1, -1, +1, 0]
- From `state-prediction-tk03-h05`: Confirms V2 LOW case uses delta [-1, -1, +1, 0]
- From `valve-action-state-prediction`: General framework for applying delta vectors and clamping

## Execution Checklist
1. **Identify valve**: V2 connects tanks B and C
2. **Compare B and C**: Given comparison is LOW (B=3 < C=9)
3. **Apply delta vector**: [-1, -1, +1, 0] for V2 in LOW case
   - A: 8 - 1 = 7
   - B: 3 - 1 = 2
   - C: 9 + 1 = 10
   - D: 9 + 0 = 9
4. **Clamp negative values**: All results are positive (7, 2, 10, 9)

## Cautions
- Requires explicit rule table for delta vectors (not provided in this task)
- Assumes only one valve opens at a time
- Depends on accurate initial state observation
- Negative levels must be clamped to zero

Current observations and environment feedback always override this skill.