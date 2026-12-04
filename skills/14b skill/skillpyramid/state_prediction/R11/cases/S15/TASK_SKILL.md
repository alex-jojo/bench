# Predict Track Toggle After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map after pressing K3 (BE inspection pair) with toggle logic and known anomalies

## Possible Strategies
1. Use track-toggle-inspection-pair mechanism for BE
2. Verify current BE track status
3. Apply toggle logic (add if absent, remove if present)
4. Note potential anomalies from historical data

## Retrieved Lessons
- Track toggle mechanism for inspection pairs (AB, CD, BE) flips presence/absence of direct connection
- K3 (BE) may show inconsistent behavior in some states (affects other E-connected tracks)
- Button press only modifies the assigned inspection pair track (BE in this case)

## Execution Checklist
1. Confirm inspection pair for K3 is BE
2. Check if BE track is present in current state
   - Current tracks: AB, AD, AE, BC, BD, BE, CD
3. Toggle BE track:
   - If present (as it is), remove it
   - If absent, add it
4. Leave all other tracks unchanged
5. Document any anomalies (unrelated track changes)

## Cautions
- While standard toggle logic only affects BE, historical data shows K3 may sometimes affect other E-connected tracks (AE, CE)
- Verify that only BE is modified in this specific state
- The same button and relationship should select the same edit, but anomalies may occur

Current observations and environment feedback always override this skill.