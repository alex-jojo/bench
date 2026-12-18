# Track Map Prediction for K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by analyzing the pre-press relationship between stations C and D and applying the toggle operation to their inspection pair track.

## Possible Strategies
1. **Identify Inspection Pair**: K2 corresponds to stations C and D.
2. **Classify Pre-Press Relationship**: Determine if C and D are directly connected, indirectly connected, or disconnected.
3. **Apply Toggle Operation**: Based on the relationship, toggle the track between C and D.
4. **Predict Resulting Map**: Calculate the new track configuration after the toggle.

## Retrieved Lessons
- **K2 Toggle Behavior**: Pressing K2 toggles the direct track between C and D (state-prediction-r05-h12).
- **Relationship Classification**: Direct connection exists if the track is present; indirect if connected via other stations (state-prediction-r05-h14).
- **Track Connectivity Analysis**: Check for indirect paths using existing tracks (state-prediction-r05-h03).

## Execution Checklist
1. **Verify Current Tracks**: Confirm existing tracks are AB, AC, AE, BD, CE, DE.
2. **Check Direct Connection**: Confirm CD is absent from current tracks.
3. **Analyze Indirect Path**: 
   - C is connected to A (AC)
   - A is connected to B (AB)
   - B is connected to D (BD)
   - This forms an indirect path C-A-B-D.
4. **Apply Toggle**: Since CD is absent and relationship is indirect, pressing K2 adds CD.
5. **Predict New Tracks**: Add CD to the existing tracks.

## Cautions
- Ensure toggle operation respects existing tracks; verify connectivity analysis with current track set.
- The relationship classification must consider all possible indirect paths, not just direct connections.

Current observations and environment feedback always override this skill.