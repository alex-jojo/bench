# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specified valve (V1, V2, V3) based on predefined delta rules for each valve-comparison case.

## Possible Strategies
1. Identify the valve and its connected tank pairs (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the case (HIGH, EQUAL, LOW)
3. Apply the predefined delta vector for the valve-case pair
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- **valve-action-state-prediction**: General framework for valve-state prediction
- **state-prediction-tk03-h20**: V3 LOW case delta is [A-1, B+1, C+1, D+0]
- **state-prediction-tk03-h01**: V3 LOW case delta matches [A-1, B+1, C+1, D+0]

## Execution Checklist
1. **Identify valve**: V3 connects tanks C and D
2. **Compare C and D**: Given comparison is LOW (C < D)
3. **Apply delta vector**: From state-prediction-tk03-h20, V3 LOW case uses [A-1, B+1, C+1, D+0]
4. **Calculate new levels**:
   - A: max(0, 0 - 1) = 0
   - B: 0 + 1 = 1
   - C: 5 + 1 = 6
   - D: 8 + 0 = 8
5. **Verify clamping**: All values ≥ 0

## Cautions
- Requires access to predefined delta rules for each valve-case pair
- Assumes fixed deltas per comparison case
- Must handle negative clamping explicitly
- Inconsistent rules in some trajectories (e.g., state-prediction-tk03-h20 notes unresolved A behavior in EQUAL case)

Current observations and environment feedback always override this skill.