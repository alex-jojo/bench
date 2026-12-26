# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water level changes in tanks A-D after opening a valve (V1, V2, or V3) based on predefined delta rules tied to pairwise comparisons (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Identify the valve and its connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the case (HIGH, EQUAL, LOW)
3. Apply the predefined delta vector for the valve and comparison case
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- **valve-action-state-prediction**: General framework for valve-state interactions, emphasizing simultaneous updates and zero-clamping
- **state-prediction-tk03-h07**: Demonstrates V1 action effects with HIGH comparison (A > B → A increases by 1)
- **state-prediction-tk03-h18**: Confirms V1 HIGH case behavior (A increases by 1)

## Execution Checklist
1. **Identify valve**: V1 connects A and B
2. **Compare A and B**: Given comparison is HIGH (A > B)
3. **Apply delta vector**: For V1 HIGH, delta = [1, 0, 0, 0] (A+1, others unchanged)
4. **Calculate new levels**:
   - A: 6 + 1 = 7
   - B: 2 + 0 = 2
   - C: 8 + 0 = 8
   - D: 9 + 0 = 9
5. **Clamp negative values**: All results ≥ 0, no clamping needed

## Cautions
- Requires accurate comparison case determination (HIGH, EQUAL, LOW)
- Delta vectors must be applied simultaneously to all tanks
- Negative levels must be explicitly clamped to zero
- Assumes only one valve operates per action

Current observations and environment feedback always override this skill.