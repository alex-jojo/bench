# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map configuration after pressing a button, considering the inspection pair's pre-press relationship and toggle operation.

## Possible Strategies
1. Verify the current state of the inspection pair's track (CD for K2)
2. Classify the pre-press relationship (direct/indirect/disconnected) based on track existence and connectivity
3. Apply the toggle operation (remove CD since it exists)
4. Predict the complete track map with the updated state

## Retrieved Lessons
- Use the inspection pair to identify the target track (CD for K2)
- Check direct connectivity first - if the track exists, relationship is direct
- If the track is absent, determine indirect connectivity through existing routes
- Toggling removes the track if present, altering connectivity

## Execution Checklist
- Confirm CD track exists in current map (it does)
- Classify pre-press relationship as direct (track present)
- Remove CD track (toggle operation)
- Verify remaining tracks: AB, AC, AD, BD, BE, CE, DE
- Confirm post-press relationship between C/D is indirect (connected via A)

## Cautions
- Ensure no other tracks are modified besides the inspection pair
- Verify connectivity paths after removal
- Assume consistent button behavior across states
- Watch for indirect connections through alternative routes

Current observations and environment feedback always override this skill.