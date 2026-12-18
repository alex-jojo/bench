# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing inspection pairs and current track connectivity.

## Possible Strategies
1. **Identify Inspection Pair**: Determine the stations associated with the button (e.g., K1 = AB).
2. **Classify Relationship**: Check if the stations have a direct track, indirect connection, or are disconnected.
3. **Apply Button Effect**: Toggle the track based on the inspection pair and relationship.
4. **Update Track Map**: Add or remove the track and verify the new connectivity.

## Retrieved Lessons
- **Button Toggling**: Pressing a button toggles the track between its inspection pair (e.g., K1 toggles AB). 
- **Relationship Classification**: 
  - **Direct**: Track exists (e.g., AB is present).
  - **Indirect**: No direct track, but stations are connected via other tracks (e.g., A-C-B).
  - **Disconnected**: No path exists between stations (e.g., BE with no connecting tracks).
- **Pre-Press Analysis**: For K1 (AB), check if a direct track exists or if an indirect path exists through other stations.

## Execution Checklist
1. **Check Current Tracks**: Verify existing tracks (AC, AD, BC, BD, CD, CE, DE).
2. **Determine Relationship for AB**:
   - A is connected to C and D (AC, AD).
   - B is connected to C and D (BC, BD).
   - Path exists via C or D (A-C-B or A-D-B), so relationship is **indirect**.
3. **Apply K1 Edit**: Since the relationship is indirect, pressing K1 adds the AB track.
4. **Update Track Map**: Add AB to the existing tracks. Final tracks: AC, AD, BC, BD, CD, CE, DE, AB.

## Cautions
- Assumes the same button and relationship always select the same edit.
- Requires accurate initial connectivity analysis. If the relationship classification is incorrect, the edit may have unintended effects.
- The button's effect is strictly based on the inspection pair, not other tracks.