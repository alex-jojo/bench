# Predict Track Modification After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 (inspection pair CD) based on the pre-press relationship between C and D

## Possible Strategies
1. Determine the pre-press relationship between C and D (direct/indirect/disconnected)
2. Apply the corresponding rule from the observed K2 behavior patterns
3. Modify the track map by adding/removing the specified track

## Retrieved Lessons
- From state-prediction-r06-h11: When CD is *direct* (track CD exists), pressing K2 adds **BC** (observed in Step 5)
- From state-prediction-r06-h13: When CD is directly connected, remove a track connected to C or D (but H11's specific case shows BC addition)
- From state-prediction-r06-h03: K2 removes AC when C-D are indirectly connected, adds DE when disconnected

## Execution Checklist
1. Check current track map for CD relationship:
   - Direct: CD track exists (current tracks include CD)
2. Apply rule for K2 when CD is direct:
   - Add BC track to the map
3. Keep all other tracks unchanged

## Cautions
- The rule for K2 when CD is direct (add BC) is based on H11 trajectory evidence
- No rule exists for K2 when CD is already direct in other contexts
- Always verify the pre-press relationship before applying the edit

Current observations and environment feedback always override this skill.