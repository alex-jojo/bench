# Button Edit Track State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button, considering the inspection pair's pre-press relationship and the button's edit rule.

## Possible Strategies
1. **Identify Inspection Pair Relationship**: Determine if the inspection pair (AB for K1) is direct, indirect, or disconnected based on current tracks.
2. **Apply Button Edit Rule**: Use the inspection pair and relationship to determine the target track and whether it should be added or removed.
3. **Predict Resulting Tracks**: Update the track list by applying the edit and verify the new connections.

## Retrieved Lessons
- **K1 (AB)**: 
  - If the relationship is **direct** (AB exists), the button removes the direct track AB.
  - If the relationship is **indirect** (AB connected via other tracks), the button adds the direct track AB.
  - If the relationship is **disconnected** (no route between A and B), the button adds a connected track (e.g., AE).
- **Relationship Classification**: 
  - **Direct**: A direct track exists between the stations.
  - **Indirect**: Stations are connected via other tracks but no direct link.
  - **Disconnected**: No route exists between the stations.

## Execution Checklist
1. **Check Current Tracks**: Verify the presence of the inspection pair track (AB). 
   - If AB exists → Relationship is **direct**.
   - If AB does not exist but stations are connected via other tracks (e.g., AC, AE, etc.) → Relationship is **indirect**.
   - If no route exists between A and B → Relationship is **disconnected**.
2. **Apply Edit Rule for K1**:
   - If **direct**: Remove AB.
   - If **indirect**: Add AB.
   - If **disconnected**: Add a connected track (e.g., AE).
3. **Update Track List**: 
   - Remove AB if it was present.
   - Add AB if it was absent and relationship is indirect.
   - Add a connected track (e.g., AE) if relationship is disconnected.
4. **Verify Resulting Connections**: Confirm the new track configuration matches the predicted state.

## Cautions
- **Assumption of Consistent Behavior**: The button's effect is deterministic based on the pre-press relationship, but edge cases (e.g., multiple indirect paths) may require further validation.
- **Track Removal/ Addition**: Ensure the edit only modifies the target track and leaves other tracks unchanged.
- **State-Dependent Effects**: The same button may have varying outcomes in different states, so always validate against the current observation.

Current observations and environment feedback always override this skill.