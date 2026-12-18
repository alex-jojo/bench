# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the pre-press relationship of the BE inspection pair.

## Possible Strategies
1. **Classify Pre-Press Relationship**: Determine if BE is directly connected, indirectly connected, or disconnected.
2. **Apply K3 Rule**: Use the rule table to determine if BE is added or removed based on its pre-press relationship.
3. **Update Track Map**: Remove or add BE accordingly and verify the new state.

## Retrieved Lessons
- **K3 Rule**: Pressing K3 toggles the BE track. If BE is present (direct), it is removed; if absent (disconnected), it is added. For indirect relationships, remove a track connected to B or E.
- **Current State**: BE is present in the initial tracks, indicating a direct relationship.

## Execution Checklist
- **Check Pre-Press Relationship**: Confirm BE is directly connected (track exists).
- **Apply Rule**: Since BE is present, pressing K3 removes it.
- **Update Tracks**: Remove BE from the track list and verify the new state.

## Cautions
- The same action may have different effects based on the current state; always verify the pre-press track configuration before applying edits.
- Ensure no other tracks are affected beyond the specified rule for K3.

Current observations and environment feedback always override this skill.