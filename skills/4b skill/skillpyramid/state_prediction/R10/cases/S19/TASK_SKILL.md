# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. **Analyze the pre-press relationship** between stations C and D in the initial track map.
2. **Determine the edit action** (add/remove) for K2 based on the relationship.
3. **Apply the edit** to the initial track map to generate the final state.

## Retrieved Lessons
- **Relationship Classification**: If stations are directly connected by a track, the relationship is **direct**. If connected via other stations, it is **indirect**. If no route exists, it is **disconnected**.
- **Edit Rules**: 
  - **Direct relationship**: Remove the inspection pair track.
  - **Indirect relationship**: Add the inspection pair track.
  - **Disconnected relationship**: Add the inspection pair track.
- **Consistency**: The same button and relationship always select the same edit, even if the trajectory shows conflicting steps.

## Execution Checklist
1. **Check the initial track map** for the presence of the track between C and D.
2. **Classify the relationship**:
   - If track CD exists: **Direct** → Remove CD.
   - If no direct track but connected via other stations (e.g., AC, AD): **Indirect** → Add CD.
   - If no route exists: **Disconnected** → Add CD.
3. **Apply the edit** (add/remove) to the initial track map.
4. **Verify the final track map** reflects the correct edit.

## Cautions
- Ensure the relationship is correctly classified based on the initial state.
- Avoid assuming edits unrelated to the inspection pair unless explicitly stated.
- The trajectory may show conflicting steps, but the rules prioritize the inspection pair's relationship and edit.

Current observations and environment feedback always override this skill.