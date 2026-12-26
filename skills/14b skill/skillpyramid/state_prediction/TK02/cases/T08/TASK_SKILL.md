# Valve State Prediction for TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve (V1, V2, or V3) based on predefined delta vectors for specific comparison states between connected tanks, clamping negative values to zero.

## Possible Strategies
1. Identify the specified valve and its connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, EQUAL, LOW) between the connected tanks
3. Retrieve the predefined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any resulting negative values to zero

## Retrieved Lessons
- **valve-delta-application**: Core logic for applying delta vectors and clamping negatives
- **state-prediction-tk02-h01**: Defines delta rules for V3 (C-D) EQUAL case as [-1, -1, +1, 0]
- **state-prediction-tk02-h10**: Shared application logic for delta vectors and clamping

## Execution Checklist
1. **Identify valve**: V3 (connected to C and D)
2. **Compare connected tanks**: C (9) and D (9) → EQUAL
3. **Retrieve delta vector**: From h01, V3 EQUAL → [-1, -1, +1, 0]
4. **Apply delta vector**:
   - A: 2 + (-1) = 1
   - B: 8 + (-1) = 7
   - C: 9 + 1 = 10
   - D: 9 + 0 = 9
5. **Clamp negatives**: No negative values in [1, 7, 10, 9]

## Cautions
- Only applies to tested cases in retrieved skills (e.g., V3 EQUAL in h01)
- Unresolved cases (e.g., V3 HIGH or LOW) require additional validation
- Delta vectors must be explicitly defined for each valve and comparison case

Current observations and environment feedback always override this skill.