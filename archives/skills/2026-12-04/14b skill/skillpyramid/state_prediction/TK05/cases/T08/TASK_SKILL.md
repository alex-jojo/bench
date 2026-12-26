# Valve Action Effects Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a valve, based on the comparison state (HIGH/EQUAL/LOW) between the valve's connected tanks.

## Possible Strategies
1. Identify valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare left and right tanks to determine relation (HIGH, EQUAL, LOW)
3. Apply pre-defined delta patterns for valve+comparison pairs
4. Calculate new levels with zero-boundary checks

## Retrieved Lessons
- From state-prediction-tk05-h15: When V3 is opened and C < D (LOW), changes are B-1, C+1, D+1
- From state-prediction-tk05-h02: V3 LOW causes B-1, C+1, D+1 (confirmed in multiple trajectories)
- From state-prediction-tk05-h05: V3 LOW leads to B-1, C+1, D+1 (observed in steps 2-3 of H05)

## Execution Checklist
1. Confirm valve is V3 and comparison is LOW (C < D)
2. Apply delta pattern:
   - B = B - 1
   - C = C + 1
   - D = D + 1
   - A remains unchanged
3. Clamp any negative values to 0
4. Verify all changes occur simultaneously

## Cautions
- Delta patterns may vary between instances; must use exact comparison relation (LOW/HIGH/EQUAL) for valve operation
- Only tested patterns for V3 LOW are B-1, C+1, D+1
- No changes to A when operating V3

Current observations and environment feedback always override this skill.