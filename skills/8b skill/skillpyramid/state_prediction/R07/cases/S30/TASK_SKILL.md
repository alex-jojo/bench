# Track Map Prediction After Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after a single toggle operation on an inspection pair, including relationship classification between the stations.

## Possible Strategies
1. Verify the current presence of the inspection pair track (BE for K3).
2. Apply the toggle operation to invert track presence (remove BE if present).
3. Calculate the resulting track configuration.
4. Classify the relationship based on the new configuration.

## Retrieved Lessons
- Use `toggle-inspection-pair-track` to invert track presence.
- Check pre-press relationship by verifying track presence.
- Classify relationships as direct/indirect/disconnected based on connectivity.

## Execution Checklist
- Confirm BE is present in current tracks (it is).
- Toggle BE: remove it from the track list.
- Update track list to exclude BE.
- Verify new connectivity between B and E: path exists via A (AB + AE), so relationship is **indirect**.

## Cautions
- Assumes toggle operation inverts track presence.
- Requires accurate initial state observation.
- Connectivity classification depends on complete track configuration.
Current observations and environment feedback always override this skill.