# Predict Track State After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3 and classify the relationship between stations B and E before the press.

## Possible Strategies
1. Identify the track associated with K3 (BE) from inspection_pairs.
2. Check if BE exists in the current track state (it does).
3. Determine that pressing K3 will remove BE.
4. Classify the relationship between B and E before the press based on existing tracks.

## Retrieved Lessons
- **Direct connection**: If the track between the pair exists in the current map.
- **Indirect connection**: If the track does not exist but stations are connected through other tracks.
- **Disconnected**: If no track exists and no alternative paths exist.

## Execution Checklist
- **Current Tracks**: AB, AD, AE, BC, BD, BE, CD
- **Button Press**: K3 (BE)
- **Track State Before Press**: BE is present
- **Classification**: Direct (track BE exists)
- **Post-Press Track State**: BE is removed

## Cautions
- Assumes consistent button-to-track mapping as defined in inspection_pairs.
- Requires accurate initial track state verification.
- The classification is based solely on pre-press track state.

Current observations and environment feedback always override this skill.