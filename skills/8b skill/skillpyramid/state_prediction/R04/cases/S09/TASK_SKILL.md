# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to a button's inspection pair (AB/CD/BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. Check if the inspection pair's track (BE for K3) exists in the current map.
2. Classify the pre-press relationship between BE:
   - **Direct** if BE track exists
   - **Indirect** if connected through other tracks (e.g., B-D-E)
   - **Disconnected** if no route exists
3. Toggle the BE track (add if absent, remove if present)
4. Validate the new track state and updated connectivity

## Retrieved Lessons
- The inspection pair BE is toggled by K3. The current track state shows BE is absent.
- The pre-press relationship between B and E is **indirect** via B-D-E path.
- Toggling BE adds the track, creating a **direct** connection.

## Execution Checklist
- Verify current tracks: AB, AD, BC, BD, CE, DE (BE absent)
- Confirm BE is not directly connected
- Check indirect connectivity through D (BD and DE)
- Toggle BE track (add it)
- Update track map to include BE

## Cautions
- Assumes no other track modifications occur during toggle
- Indirect connectivity depends on existing tracks (BD and DE must be present)
- No disconnected cases observed in this configuration

Current observations and environment feedback always override this skill.