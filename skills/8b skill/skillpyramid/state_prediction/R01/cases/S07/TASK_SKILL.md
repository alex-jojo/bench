# Track Map Prediction After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3, focusing on the inspection pair BE and applying toggle rules to determine the resulting track configuration.

## Possible Strategies
1. **Analyze Pre-Press Relationship**: Determine if BE is directly connected, indirectly connected, or disconnected using current tracks.
2. **Apply K3 Rule**: Toggle the BE track (add if absent, remove if present).
3. **Predict Resulting Map**: Update the track configuration with the new state of the BE track.

## Retrieved Lessons
- **Pre-Press Relationship Check**: BE is indirectly connected via D (BD and DE tracks). 
- **K3 Toggle Logic**: Adds BE track since it is absent.
- **Track Configuration Update**: Include BE in the final track list.

## Execution Checklist
- **Current Tracks**: AC, AD, AE, BD, CE, DE
- **K3 Action**: Add BE track (since it is absent)
- **Resulting Tracks**: AC, AD, AE, BD, CE, DE, BE

## Cautions
- Ensure no other tracks are modified besides BE.
- Verify connectivity logic accounts for all existing tracks.
- The pre-press relationship classification must be accurate for correct edit application.

Current observations and environment feedback always override this skill.