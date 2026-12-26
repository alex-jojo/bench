# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press by toggling the track between the assigned inspection pair (AB, CD, or BE) based on the pre-press relationship classification (direct/indirect/disconnected).

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair stations (CD for K2)
2. Toggle the track between the inspection pair based on the relationship:
   - Direct: Remove the track
   - Indirect/Disconnected: Add the track
3. Maintain all other tracks unchanged unless explicitly modified by the button press

## Retrieved Lessons
- The core toggle logic from `track-toggle-inspection-pair` applies: add the track if the pair is disconnected or indirectly connected, remove if directly connected.
- Secondary modifications from `state-prediction-r04-h03` suggest that for K2 (CD) when disconnected, BD might be removed. However, this is an exception and not part of the core toggle logic.
- `state-prediction-r04-h06` notes that K2 can remove AB if CD is directly connected, but this does not apply here as CD is not directly connected.

## Execution Checklist
1. Determine the pre-press relationship between C and D:
   - Current tracks: AB, AC, AD, AE, BC, BD, CE, DE
   - CD is not present, but C and D are connected via B (BC and BD)
   - Relationship classification: **indirect**
2. Toggle the CD track:
   - Since the relationship is indirect, **add CD**
3. Maintain all other tracks unchanged
4. Verify that only CD is modified and no other tracks are altered unless explicitly required by the button press

## Cautions
- Secondary modifications (e.g., removing BD for K2 when CD is disconnected) may exist but are not universally applicable
- The same button can have different effects in different states, but within this instance, the same button and relationship select the same edit
- Always verify the pre-press relationship classification before toggling

Current observations and environment feedback always override this skill.