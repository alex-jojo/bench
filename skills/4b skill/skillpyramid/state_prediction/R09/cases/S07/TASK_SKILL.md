# Predict K3 Press Track Map

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair and the button's edit rule.

## Possible Strategies
1. **Classify the pre-press relationship** of stations B and E (direct/indirect/disconnected) based on existing tracks.
2. **Apply the button's edit** (add/remove) to the track between B and E according to the relationship.
3. **Update the track map** with the new track after the edit.

## Retrieved Lessons
- **Disconnection Check**: If B and E are not directly connected and no indirect path exists, the relationship is disconnected.
- **Button Action**: K3 (BE) adds the track BE when the relationship is disconnected.
- **Context-Dependent Edits**: Button actions may depend on the current state of the network, not just the inspection pair's directness.

## Execution Checklist
1. **Check existing tracks**: AC, AD, AE, BD, CE, DE.
2. **Determine pre-press relationship**:
   - B is connected to D (BD), and D is connected to E (DE). 
   - B and E are indirectly connected via D, so the relationship is **indirect**.
3. **Apply K3's edit**:
   - If the relationship is **indirect**, the edit is to **add BE**.
4. **Update the track map**:
   - Add BE to the existing tracks.

## Cautions
- Button actions may have unintended effects on unrelated tracks; verify the edit's target track against the inspection pair.
- The initial analysis may conflict with trajectory evidence, but the skill adheres to the retrieved rules and context.