# Track State Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button and classify the connectivity state of the assigned pair before the press.

## Possible Strategies
1. Identify the track associated with the pressed button (K3 → BE)
2. Toggle the presence of the BE track (remove since it exists in current state)
3. Analyze connectivity between BE stations post-toggling

## Retrieved Lessons
- **Track Toggle Logic**: Pressing K3 removes the BE track (already present in current state)
- **Connectivity Classification**: Before the press, BE has a direct track
- **State Preservation**: All tracks not in inspection pairs remain unchanged

## Execution Checklist
- **Verify Current Tracks**: Confirm BE is present in initial state
- **Toggle Track**: Remove BE from tracks
- **Predict New Tracks**: Remaining tracks are AB, AD, AE, BC, BD, CD
- **Classify Pre-Press State**: BE pair is directly connected (track exists)

## Cautions
- Assumes consistent button action effects
- Requires accurate initial track state verification
- Classification depends solely on the map state before the toggle

Current observations and environment feedback always override this skill.