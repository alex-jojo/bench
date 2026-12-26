

## Classification Rules
Before pressing any button, determine the relationship between the assigned stations:
1. **Direct**: If a track directly connects the two stations (regardless of other routes)
2. **Indirect**: If no direct track exists but stations are connected through other stations
3. **Disconnected**: If no route exists between the stations
Use this classification to determine whether to add or remove the track.

## Button-Track Mapping Rule
Each button press **only affects the track pair specified in `inspection_pairs`**. For example, K1 toggles AB, K2 toggles CD, and K3 toggles BE. Other tracks remain unchanged.

## Toggle Logic Rule
When pressing a button: 1) Check if the assigned track pair exists in the current map. 2) If present, remove it; if absent, add it. Never modify other tracks.

## Action Selection
Based on classification, apply the following:
- **Direct**: Remove the existing track
- **Indirect**: Add the track to create a direct connection
- **Disconnected**: Add the track to establish a connection
