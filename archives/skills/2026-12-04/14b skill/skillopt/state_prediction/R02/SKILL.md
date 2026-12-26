

## Button-Track Mapping Rules
Each button corresponds to a specific track pair:
- K1: AB
- K2: CD
- K3: BE
Always modify the exact track pair specified by the button, regardless of other tracks.

## Relationship Classification Rules
To determine the relationship between a station pair:
1. Check if the direct track exists in the current map.
2. If not, check for indirect connectivity via BFS/DFS through other stations.
3. If no path exists, classify as disconnected.

## Add/Remove Decision Logic
When modifying a track pair:
1. If disconnected: add the track
2. If direct: remove the track
3. If indirect: leave unchanged
This aligns with the task's one-track-per-press requirement.

## Undirected Track Handling
Treat all tracks as undirected. For example, AD and DA represent the same track. Always check both directions when evaluating connectivity.
