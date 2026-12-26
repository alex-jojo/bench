# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening a specified valve (V1, V2, V3) based on initial levels and pairwise comparisons between connected tanks.

## Possible Strategies
1. Identify the valve and its connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the case (HIGH, EQUAL, LOW)
3. Apply the predefined delta vector for the valve and comparison case
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- From valve-action-state-prediction: General framework for valve action prediction using comparison cases and rule tables
- From state-prediction-tk03-h07: For V3 EQUAL case, apply delta [-1, 0, -1, 0] (A-1, C-1)
- From state-prediction-tk03-h13: Confirms V3 EQUAL case applies delta [-1, 0, -1, 0] (A-1, C-1)

## Execution Checklist
1. **Identify valve**: V3 (connected to C and D)
2. **Determine comparison case**: C and D are EQUAL (7 = 7)
3. **Apply delta vector**: [-1, 0, -1, 0] (A-1, C-1)
4. **Calculate new levels**:
   - A: max(0, 1 + (-1)) = 0
   - B: 9 + 0 = 9
   - C: max(0, 7 + (-1)) = 6
   - D: 7 + 0 = 7
5. **Verify clamping**: All levels ≥ 0

## Cautions
- Only applies to V3 EQUAL case as defined in retrieved rules
- Assumes no other rules apply to this specific valve-comparison combination
- Does not account for untested scenarios (e.g., V3 HIGH or LOW cases)

Current observations and environment feedback always override this skill.