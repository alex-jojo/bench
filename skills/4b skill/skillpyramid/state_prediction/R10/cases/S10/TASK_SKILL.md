# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the corresponding edit.

## Possible Strategies
1. Analyze the current tracks to determine the relationship (direct, indirect, disconnected) between stations C and D.
2. Identify the edit action for K2 based on the relationship (add or remove).
3. Apply the edit to the track map and update the tracks accordingly.

## Retrieved Lessons
- **Relationship Determination**: Check if stations C and D are directly connected (direct), connected via other stations (indirect), or not connected at all (disconnected).
- **Edit Logic**: 
  - **Direct**: Remove the track between the stations.
  - **Indirect**: Add the track between the stations.
  - **Disconnected**: Add the track between the stations.
- **Consistency Check**: Ensure the edit action aligns with the button's predefined behavior and the current track state.

## Execution Checklist
1. **Current Tracks**: AC, AE, BC, BD, BE, CE, DE.
2. **Inspection Pair**: CD.
3. **Relationship Check**:
   - C is connected to A, B, E.
   - D is connected to B, E.
   - Path from C to D: C-B-D (via B).
   - **Relationship**: Indirect (connected via B).
4. **Edit Action**:
   - Indirect → Add track CD.
5. **Apply Edit**: Add CD to the track map.

## Cautions
- Ensure the relationship is correctly classified based on current tracks.
- Verify that the edit action aligns with the button's predefined behavior.
- The same button and relationship always select the same edit, but the exact target track may vary based on the current state.
- Current observations and environment feedback always override this skill.