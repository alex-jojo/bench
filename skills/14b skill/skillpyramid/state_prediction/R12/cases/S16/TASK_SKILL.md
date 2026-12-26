# Track Edit Prediction for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after pressing K1 (AB inspection pair) based on the pre-press relationship classification (direct/indirect/disconnected).

## Possible Strategies
1. Classify AB relationship in the initial state:
   - Direct: AB track exists
   - Indirect: No AB track but A-B connected via other stations
   - Disconnected: No path between A and B

2. Apply K1's rule for the identified relationship:
   - Direct: Remove AB track
   - Indirect: Add AB track
   - Disconnected: Add AB track

3. Update the track map by applying the edit while preserving all other tracks

## Retrieved Lessons
- From state-prediction-r12-h20: Direct AB relationship leads to AB track removal (confirmed in step 6)
- From state-prediction-r12-h12: K1 edits target the inspection pair's track (AB) based on relationship status
- From state-prediction-r12-h02: Direct AB relationship triggers removal of BE track (conflicting with other evidence)

## Execution Checklist
1. Confirm initial tracks: [AB, AD, AE, BC, BD, BE, CE]
2. Classify AB relationship:
   - Direct (AB track exists)
3. Apply K1 rule for direct relationship:
   - Remove AB track
4. Final track configuration:
   - [AD, AE, BC, BD, BE, CE]

## Cautions
- Conflicting rules exist in retrieved skills (some suggest removing BE instead of AB)
- Relationship classification depends only on direct track existence, not overall connectivity
- No explicit rule table provided - patterns must be inferred from trajectory evidence
- Always verify with current observation before applying edits

Current observations and environment feedback always override this skill.