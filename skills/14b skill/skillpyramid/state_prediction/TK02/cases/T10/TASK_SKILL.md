# Valve State Prediction for Water Level Changes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve (V1, V2, or V3) based on predefined delta vectors for specific comparison states between connected tanks, clamping negative values to zero.

## Possible Strategies
Apply valve-specific delta vectors based on comparison states between connected tanks, using observed rules from trajectory H01 and H09. For V1 (A-B), when comparison is HIGH (A > B), apply delta [-1, 0, -1, +1].

## Retrieved Lessons
- **valve-delta-application**: Provides core logic for applying delta vectors and clamping negative values.
- **state-prediction-tk02-h10**: Defines tested delta vectors for V1 (EQUAL → [+1, 0, 0, -1]), though not directly for HIGH.
- **state-prediction-tk02-h01**: Observed that for V1 (A-B) when HIGH, delta is [A-1, B+0, C-1, D+1] (e.g., [9,8,11,9] → [8,8,10,10]).
- **state-prediction-tk02-h09**: Confirms V1 HIGH delta as [-1, 0, -1, +1].

## Execution Checklist
1. Identify valve V1 (connected to A and B)
2. Compare A (5) vs B (2) → HIGH (A > B)
3. Retrieve delta vector for V1-HIGH: [-1, 0, -1, +1]
4. Apply delta to before state [5, 2, 7, 9]:
   - A: 5 + (-1) = 4
   - B: 2 + 0 = 2
   - C: 7 + (-1) = 6
   - D: 9 + 1 = 10
5. Clamp any negative values to zero (not needed here)
6. Final levels: [4, 2, 6, 10]

## Cautions
- Assumes predefined delta rules are accurate for observed cases (e.g., V1-HIGH from H01/H09).
- Does not account for untested cases (e.g., V1-EQUAL or V1-LOW without explicit rules).
- Requires accurate comparison state detection (A > B for V1-HIGH).

Current observations and environment feedback always override this skill.