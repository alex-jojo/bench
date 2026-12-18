

## Relationship Classification

- **direct**: Stations have a direct track (track exists between them)
- **indirect**: Stations are connected through other stations (path exists without direct track)
- **disconnected**: No path exists between stations

**Precedence**: Check for direct track first, then indirect paths, default to disconnected.

## Button-Specific Edits

| Button | Direct Action | Indirect Action | Disconnected Action |
|--------|---------------|------------------|---------------------|
| K1 (AB) | Remove AB | Add AB | Add AC |
| K2 (CD) | Remove CD | Add BE | Add BE |
| K3 (BE) | Remove BE | Add CE | Add CE |

## State-Dependent Operations

- **Add track**: If relationship is direct, keep existing track; if indirect/disconnected, add the target track
- **Remove track**: If relationship is direct, remove the track; if indirect/disconnected, do not modify
- **Validation**: After each edit, verify connectivity using BFS/DFS for path existence

## Rule: Track Toggle Operation

When applying an edit:
- If the track between the inspection pair exists, remove it
- If it does not exist, add the track specified by the button's indirect/disconnected action

This ensures the map state changes predictably and aligns with the goal configuration.

## Rule: State Dependency Validation

Before applying any edit, verify:
- The inspection pair's current relationship
- The presence/absence of the direct track
- The impact of the edit on connectivity

This prevents incorrect modifications that disrupt required paths.

## General Behavior
- Each button press modifies exactly one track based on the inspection pair's pre-press relationship (direct/indirect/disconnected).
