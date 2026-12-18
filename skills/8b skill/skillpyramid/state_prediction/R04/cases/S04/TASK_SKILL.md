# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to a button's inspection pair (AB/CD/BE) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. Confirm inspection pair CD's current track status from the initial observation.
2. Classify relationship as direct/indirect/disconnected based on track presence and connectivity.
3. Apply K2 button's toggle operation to CD track.
4. Predict resulting track configuration after the toggle.

## Retrieved Lessons
- The inspection pair CD is directly connected by a track (CD is present in the initial observation).
- Toggling CD will remove the track, altering connectivity between C and D.
- After removal, C and D remain connected through alternative routes (C-A-D).

## Execution Checklist
- Verify CD track is present in initial observation (confirmed: yes).
- Classify pre-press relationship as direct (track exists).
- Toggle CD track by removing it (action: K2).
- Update track map to exclude CD while retaining all other tracks.

## Cautions
- Assumes the track map is static during classification.
- Disconnected cases are theoretical; no observed examples in trajectories.
- Ensure no other tracks are modified besides the inspection pair's target.

Current observations and environment feedback always override this skill.