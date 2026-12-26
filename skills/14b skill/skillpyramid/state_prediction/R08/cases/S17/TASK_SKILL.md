# Track Map Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button press K1 in a track map with five stations (A-E).

## Possible Strategies
1. Determine the pre-press relationship between A and B (direct/indirect/disconnected).
2. Apply the rule for K1 based on this relationship.
3. Modify the track map accordingly.

## Retrieved Lessons
- From **state-prediction-r08-h13**: K1 (AB) adds AB when the relationship is indirect.
- From **state-prediction-r08-h19**: K1 (AB) removes a track connected to B (e.g., BC) when the relationship is direct.
- From **state-prediction-r08-h02**: K1 (AB) adds CE when the relationship is disconnected.

## Execution Checklist
1. **Analyze AB's relationship**:
   - Direct: AB track exists (current tracks include AB).
   - Indirect: No direct AB track but connected via other stations.
   - Disconnected: No path between A and B.

2. **Apply K1's edit**:
   - If **direct**: Remove a track connected to B (e.g., BC, based on H19).
   - If **indirect**: Add AB (based on H13).
   - If **disconnected**: Add CE (based on H02).

3. **Update the track list**:
   - Current tracks: AB, AC, AD, AE, BC, BD, BE, CE.
   - If direct: Remove BC → New tracks: AB, AC, AD, AE, BD, BE, CE.

## Cautions
- Rules for K1 when AB is direct are inferred from limited examples (e.g., H19). No explicit rule exists for this scenario.
- If the relationship is indirect or disconnected, apply the corresponding rule from H13 or H02.
- Always verify the pre-press relationship before applying edits.

Current observations and environment feedback always override this skill.