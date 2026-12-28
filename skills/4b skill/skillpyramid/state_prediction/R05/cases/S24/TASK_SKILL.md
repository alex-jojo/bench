# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the current state and rules for track edits.

## Possible Strategies
1. Classify the relationship between stations B and E before the press (direct/indirect/disconnected).
2. Apply the corresponding edit (add/remove track) for K3 based on the relationship.
3. Update the track map accordingly.

## Retrieved Lessons
- **Relationship Classification**: If BE is direct (track exists), the edit removes the track. If disconnected, the edit adds the track.
- **Track Editing Logic**: K3's edit depends on the inspection pair's relationship, not other tracks.

## Execution Checklist
1. **Check Current Tracks**: Verify if BE is present in the initial state.
2. **Classify Relationship**:
   - If BE is present → direct.
   - If no direct track but connected via other stations → indirect.
   - If no connection → disconnected.
3. **Apply Edit**:
   - For direct: Remove BE.
   - For indirect: Add BE.
   - For disconnected: Add BE.
4. **Update Track Map**: Remove or add BE as per the classification.

## Cautions
- Ensure the edit aligns with the inspection pair's relationship, not other tracks.
- Verify the action's effect in the current state. If the example shows conflicting behavior (e.g., adding CE instead of BE), recheck the rules or environment feedback.
- Current observations and environment feedback always override this skill.