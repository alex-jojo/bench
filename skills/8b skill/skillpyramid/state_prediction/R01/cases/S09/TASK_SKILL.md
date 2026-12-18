# Predict Track Relationship for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the pre-press relationship for inspection pair BE using track presence and connectivity analysis.

## Possible Strategies
1. Verify current track presence for BE pair
2. Check indirect connectivity through other stations
3. Apply K3's track modification (add/remove BE)
4. Predict post-press track configuration

## Retrieved Lessons
- **BE Track Status**: The current tracks [AB, AD, BC, BD, CE, DE] do not include BE. 
- **Connectivity Analysis**: B is connected to D (BD), and D is connected to E (DE), creating an indirect path between B and E.
- **K3 Rule**: Pressing K3 toggles the BE track. Since BE is absent, it will be added.

## Execution Checklist
- **Verify Track Presence**: Confirm BE is not in the current track list
- **Check Indirect Path**: Validate B-D-E connectivity exists
- **Apply K3 Edit**: Add BE track to the map
- **Update Track Configuration**: Include BE in the final track list

## Cautions
- Ensure no other track modifications occur during the press
- Verify connectivity rules assume undirected tracks (BE = EB)
- The addition of BE creates a direct connection between B and E

Current observations and environment feedback always override this skill.