# Track Relationship Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track relationship (direct, indirect, disconnected) between inspection pair stations after applying a button press that toggles the inspection pair's track.

## Possible Strategies
1. Identify the inspection pair (AB for K1)
2. Check if the track between the inspection pair stations exists in the current map
3. Apply the toggle operation to the inspection pair track
4. Classify the relationship based on the updated map state

## Retrieved Lessons
- The inspection pair K1 corresponds to stations AB
- The current track state does not include AB
- Toggling AB will add the track since it is absent
- Direct relationship exists when the inspection pair track is present

## Execution Checklist
- Verify the inspection pair (AB) for K1
- Confirm AB track is absent in current state (AC, AD, BC, BD, CD, CE, DE)
- Apply toggle operation to add AB track
- Classify relationship as direct since AB track is now present

## Cautions
- Assumes the toggle operation follows deterministic rules
- Requires accurate initial track state verification
- Only affects the inspection pair's track (AB)
- Does not handle indirect connections or other track modifications

Current observations and environment feedback always override this skill.