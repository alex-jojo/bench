# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair and the rule table.

## Possible Strategies
1. **Classify the pre-press relationship** of BE (direct/indirect/disconnected) based on current tracks.
2. **Determine the edit action** for K3 (add/remove) using the rule table.
3. **Apply the edit** to the current track map.
4. **Output the final track list** after the edit.

## Retrieved Lessons
- **Rule for K3**: If the pre-press relationship is **disconnected**, add BE. If **indirect**, add BE. If **direct**, remove BE (based on trajectory evidence).
- **Current Tracks**: BE is already present, so the relationship is **direct**.
- **Edit Action**: Remove BE when the relationship is direct.

## Execution Checklist
1. **Classify BE's pre-press relationship**:
   - Current tracks include BE → **Direct**.
2. **Determine edit action**:
   - Direct → **Remove BE**.
3. **Apply edit**:
   - Remove BE from the track list.
4. **Output final tracks**:
   - After removing BE, the tracks are AB, AE, BC, BD, CE, DE.

## Cautions
- Ensure the edit action matches the pre-press relationship.
- Verify that the rule table applies consistently to the current state.
- If BE is already present, the edit is to remove it, not add it.