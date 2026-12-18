

# Button Edit Rules and Pre-Press Relationship Classification

## Application Procedure
1. **Identify the inspection pair** for the button (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. **Check the current state** of the track between the inspection pair stations:  
   - **Direct**: Track exists (e.g., AB is present).  
   - **Indirect**: Track is absent but stations are connected via other tracks (e.g., A→D→B).  
   - **Disconnected**: Track is absent and no alternative path exists.  
3. **Apply the button's toggle effect**:  
   - If the track exists, remove it.  
   - If the track is absent, add it.  
4. **Update the track map** and reclassify relationships for other pairs if needed.  

## Conditional Rules
- **K1 (AB)**:  
  - **Pre-press relationship**:  
    - **Direct** if AB is present.  
    - **Indirect** if AB is absent but A and B are connected via other tracks (e.g., A→D→B).  
    - **Disconnected** if no path exists between A and B.  
  - **Effect**: Toggles the AB track.  

- **K2 (CD)**:  
  - **Pre-press relationship**:  
    - **Direct** if CD is present.  
    - **Indirect** if CD is absent but C and D are connected via other tracks (e.g., C→E→D).  
    - **Disconnected** if no path exists between C and D.  
  - **Effect**: Toggles the CD track.  

- **K3 (BE)**:  
  - **Pre-press relationship**:  
    - **Direct** if BE is present.  
    - **Indirect** if BE is absent but B and E are connected via other tracks (e.g., B→D→E).  
    - **Disconnected** if no path exists between B and E.  
  - **Effect**: Toggles the BE track.  

## Unresolved Cases
1. **Button Effects on Non-Inspection Tracks**:  
   - Some trajectories suggest buttons may affect tracks unrelated to their inspection pair (e.g., K1 removing BE, K3 adding DE). This contradicts the rule that buttons only toggle their inspection pair's track.  
   - **Resolution**: Assume the primary effect is on the inspection pair's track, but untested interactions may occur.  

2. **Indirect Path Ambiguity**:  
   - Classifying relationships as **indirect** requires verifying alternative routes (e.g., A→D→B for AB). Trajectories may omit explicit details about these paths.  
   - **Resolution**: Use the presence of other tracks to infer indirect connectivity.  

3. **Contradictory Trajectory Steps**:  
   - Pressing K3 (BE) in some steps removes BE (direct → disconnected), while in others, it adds DE (unrelated track). This suggests inconsistent behavior.  
   - **Resolution**: Assume the primary rule (toggle BE) applies unless explicit evidence of alternative behavior exists.  

4. **Goal Achievement and Track Removal**:  
   - Trajectories show tracks (e.g., CD) being removed despite being part of the goal. This may indicate untested rules or data inconsistencies.  
   - **Resolution**: Prioritize the toggle rule for the inspection pair, but note potential exceptions.  

## Example
**Initial Map**: AB, AD, BC, BE, CD, DE  
**Button Press**: K3 (BE)  
- **Pre-Press Relationship**: BE is present → **direct**.  
- **Effect**: Remove BE.  
- **Post-Press Map**: AB, AD, BC, CD, DE  
- **New Relationships**:  
  - AB: Direct (present).  
  - CD: Direct (present).  
  - BE: Disconnected (absent, no alternative path).  

## Notes
- **Consistency**: The same button always toggles its inspection pair's track.  
- **Edge Cases**: Indirect relationships require analyzing alternative paths.  
- **Unresolved**: Ambiguities in trajectory steps may reflect data errors or untested rules.  

This skill provides a deterministic framework for predicting track maps and relationships, while acknowledging unresolved ambiguities in observed trajectories.