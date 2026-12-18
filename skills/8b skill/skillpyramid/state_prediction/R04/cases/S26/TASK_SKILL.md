# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to a button's inspection pair (AB/CD/BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. Check if the inspection pair's track (AB for K1) exists in the current map
2. Classify pre-press relationship using track presence and connectivity
3. Apply toggle operation to the target track
4. Predict resulting track map state

## Retrieved Lessons
- The inspection pair AB is directly connected by a track (AB) in the current map
- The pre-press relationship classification follows: 
  - Direct: Track exists between stations
  - Indirect: Stations connected through other tracks
  - Disconnected: No route exists between stations

## Execution Checklist
- Verify current track map contains AB (confirmed present)
- Classify pre-press relationship as **direct** (track exists)
- Apply K1 action to **remove** AB track
- Update track map to exclude AB
- Confirm post-press tracks: AC, AD, AE, BC, BD, CD

## Cautions
- Assumes no other tracks are modified during toggle
- Connectivity analysis must consider all existing tracks
- Disconnected states are theoretical; no examples in current context

Current observations and environment feedback always override this skill.