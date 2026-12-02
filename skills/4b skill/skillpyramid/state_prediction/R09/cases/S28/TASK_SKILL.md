# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the connection state of stations C and D before the press.

## Possible Strategies
1. Identify the track associated with K2 (CD).
2. Check if CD is currently present in the track map.
3. Classify CD's connection state (direct/indirect/disconnected) based on existing tracks.
4. Toggle CD's presence in the track map.

## Retrieved Lessons
- **Button Press Effect**: Pressing K2 toggles the presence of the track between stations C and D.
- **Track Presence Check**: CD is not present in the current track map (initial observation: AB, AD, AE, BC, BD, BE, CE, DE).
- **Connection Classification**: C and D are indirectly connected via B (BC and BD).

## Execution Checklist
- **Check CD Presence**: CD is not in the current tracks.
- **Toggle CD**: Add CD to the track map.
- **Classify CD Before Press**: C and D are indirectly connected via B.

## Cautions
- The same button always selects the same edit, but effects depend on current track state.
- Ensure no cross-benchmark assumptions.
- The classification of CD as indirect is based on existing tracks (BC and BD).