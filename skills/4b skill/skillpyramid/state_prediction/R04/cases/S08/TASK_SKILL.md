# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, focusing on the inspection pair CD and its pre-press relationship.

## Possible Strategies
1. **Analyze Current Tracks**: Check the existing tracks to determine if CD is directly connected (direct), indirectly connected (indirect), or disconnected.
2. **Determine Relationship**: Classify CD's relationship based on the presence of direct tracks or paths.
3. **Apply Edit**: Use the predefined rule for K2 (CD) to add or remove a track based on the relationship.
4. **Generate Final Map**: Combine the original tracks with the edit to produce the final track map.

## Retrieved Lessons
- **K2 (CD) Edit Logic**: If CD is disconnected, the edit is to add CD (state-prediction-r04-h13).
- **Relationship Classification**: CD is disconnected because there is no direct track between C and D (state-prediction-r04-h13, state-prediction-r04-h18).
- **Track Addition for Disconnected Pairs**: When the pair is disconnected, the edit adds a track connecting the stations (state-prediction-r04-h18).

## Execution Checklist
1. **Current Tracks Check**: Confirm CD is not present in the initial tracks (AB, AC, BC, BD, CE, DE).
2. **Relationship Classification**: Determine CD is disconnected (no direct track, no indirect path).
3. **Apply Edit**: Add CD to the track map.
4. **Final Map Generation**: Include all original tracks plus CD.

## Cautions
- Ensure the relationship classification is accurate based on current tracks.
- Verify that the edit aligns with the button's predefined rule (add CD for disconnected pairs).
- Current observations and environment feedback always override this skill.