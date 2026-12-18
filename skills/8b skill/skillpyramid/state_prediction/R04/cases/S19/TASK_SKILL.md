# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to a button's inspection pair (AB, CD, BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. Check if the inspection pair's track (CD for K2) exists in the current track map
2. Classify the pre-press relationship based on track presence and connectivity
3. Toggle the track's presence (add if absent, remove if present)
4. Predict the resulting track map and post-press relationship

## Retrieved Lessons
- Use relationship classification to determine toggle operation and target track
- Only toggles the inspection pair's track; does not affect other tracks
- Relationship classification assumes the track map is static during classification

## Execution Checklist
- Verify current track presence for inspection pair CD: Absent
- Classify relationship: Indirect (connected through A/B)
- Toggle operation: Add CD track
- Update track map: Add CD to existing tracks [AB, AC, AD, BC, BD, CE, DE]

## Cautions
- Ensure toggle operation respects existing network connections
- Disconnected cases are theoretical; no observed examples in trajectories
- Current observations and environment feedback always override this skill