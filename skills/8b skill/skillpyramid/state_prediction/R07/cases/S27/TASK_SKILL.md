# Track State Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing a button and classifies the pre-press relationship between inspection pair stations.

## Possible Strategies
1. Confirm current track presence for inspection pair (AB)
2. Apply K1 toggle to remove AB track
3. Classify new relationship between A and B

## Retrieved Lessons
- toggle-inspection-pair-track (deterministic track modification)
- state-prediction-r07-h14 (post-operation relationship classification)
- state-prediction-r07-h01 (pre-press relationship determination)

## Execution Checklist
- Verify AB track exists in current state (confirmed)
- Toggle AB track (removed)
- Check connectivity between A and B after removal:
   - A connected to C/D/E
   - B connected to C/D/E
   - Indirect connection through shared stations

## Cautions
- Assumes inspection pair track is present initially
- Confirms only the inspection pair's track is modified
- Validates classification against updated map state

Current observations and environment feedback always override this skill.