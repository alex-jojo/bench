# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Toggle the track corresponding to K2's inspection pair (CD) and determine the pre-press relationship (direct, indirect, disconnected) based on track existence and connectivity.

## Possible Strategies
1. Check if track CD exists in the current map
2. Classify pre-press relationship using existing tracks
3. Apply K2's toggle operation to track CD
4. Predict post-press track map with updated connections

## Retrieved Lessons
- Use inspection pair CD for K2 button operations
- Track CD is absent in current map (before: AB, AD, AE, BC, BD, BE, CE, DE)
- Stations C and D are indirectly connected via B (BC and BD tracks)
- Toggle operation adds track CD when absent

## Execution Checklist
- Verify CD track absence in current map
- Confirm indirect connection through BC and BD tracks
- Apply K2 action to add CD track
- Update track map with new CD track

## Cautions
- Assumes inspection pair CD corresponds to track CD
- Depends on accurate initial track observation
- No observed disconnected cases in this configuration

Current observations and environment feedback always override this skill.