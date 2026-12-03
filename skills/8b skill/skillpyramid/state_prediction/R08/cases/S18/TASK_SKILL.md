# Track Classification Before Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the connection type (direct, indirect, disconnected) between stations in an inspection pair before a button press, based on the current track map.

## Possible Strategies
1. Check if the inspection pair's track exists directly in the current map
2. If not, verify if alternative routes exist through other tracks
3. Confirm connectivity status based on pre-press track configuration

## Retrieved Lessons
- Use track presence/absence to determine connection types (from track-toggle-classification)
- Only the inspection pair's track is toggled; other tracks remain unchanged
- Indirect paths require alternative track connections when the direct track is absent

## Execution Checklist
- Verify the current track map contains the inspection pair's track (e.g., AB)
- Confirm no alternative routes exist if the direct track is absent
- Classify as direct if the track exists, indirect if connected via other tracks, or disconnected if no paths exist

## Cautions
- The classification is based solely on the pre-press state, not the post-press outcome
- Ensure the inspection pair's track is the only one modified by the button press
- Current track configuration is critical for accurate classification

Current observations and environment feedback always override this skill.