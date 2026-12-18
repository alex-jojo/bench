# Track Relationship Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state and classify the relationship (direct/indirect/disconnected) between inspection pair stations after pressing a button that toggles their track.

## Possible Strategies
1. Confirm the inspection pair for the button (K1 → AB)
2. Check if the direct track (AB) exists in the current map
3. Analyze connectivity via alternative routes if the direct track is absent
4. Apply the toggle operation to add/remove the direct track
5. Classify the relationship based on the updated map state

## Retrieved Lessons
- The inspection pair K1 corresponds to stations A and B
- Current tracks: AC, AD, BC, BD, DE (AB is absent)
- Toggling AB will add the track if absent
- Connectivity analysis shows A and B are indirectly connected via C/D

## Execution Checklist
- Verify inspection pair mapping (K1 → AB)
- Confirm AB is not in current tracks
- Check indirect routes: A-C-B and A-D-B exist
- Apply toggle to add AB track
- Update track list to include AB
- Classify pre-press relationship as indirect (no direct track but indirect routes exist)

## Cautions
- Ensure no other tracks are modified outside the inspection pair
- Verify indirect routes exist before classifying as indirect
- The toggle operation is deterministic based on current track state

Current observations and environment feedback always override this skill.