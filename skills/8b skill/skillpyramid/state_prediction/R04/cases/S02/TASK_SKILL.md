# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to a button's inspection pair (AB, CD, BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K2 → CD)
2. Classify pre-press relationship by checking track presence and connectivity
3. Toggle the track's presence (remove if present, add if absent)
4. Predict the resulting track map and new relationship

## Retrieved Lessons
- The inspection pair CD is directly connected by a track in the current map
- Removing CD will create an indirect connection through existing tracks (AC-AD)
- Only the inspection pair's track is modified; all other tracks remain unchanged

## Execution Checklist
- Verify current tracks include CD (confirmed in before state)
- Classify pre-press relationship as direct (track exists)
- Toggle CD track (remove it from the map)
- Confirm remaining tracks: AB, AC, AD, BD, BE, CE
- Validate post-press relationship is indirect (connected through A)

## Cautions
- The classification assumes the track map is static during analysis
- Other tracks remain unchanged during the toggle operation
- The relationship classification must consider the full track map state

Current observations and environment feedback always override this skill.