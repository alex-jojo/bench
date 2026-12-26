

## Button Edit Rules

### Relationship Classification
- **Direct**: Inspection pair has a direct track (e.g., AB exists for K1).
- **Indirect**: Inspection pair has no direct track but is connected via other stations (e.g., B-E connected via C-D-E).
- **Disconnected**: No path exists between inspection pair stations.

### Button Actions
| Button | Direct | Indirect | Disconnected |
|--------|--------|----------|--------------|
| K1 (AB) | Remove AB | Add AB | Add AB |
| K2 (CD) | Remove CD | Add CD | Add CD |
| K3 (BE) | Remove BE | Add BE (if indirect via non-DE path) | Add BE |

**Exception**: If indirect connection exists through specific tracks, remove those tracks (e.g., K3 removes DE when BE is indirectly connected via C-D-E).

**Rule 4: Relationship Classification**
- *Direct*: A direct track exists between the inspection pair.
- *Indirect*: No direct track, but a path exists through other stations.
- *Disconnected*: No path exists between the inspection pair.

**Rule 1: Button K1 (AB)**
- If the relationship between A and B is *direct* (track AB exists), the action removes track AB.
- If the relationship is *disconnected* (no path between A and B), the action adds track AB.

**Rule 2: Button K3 (BE)**
- If the relationship between B and E is *direct* (track BE exists), the action removes track BE.
- If the relationship is *indirect* (connected via other stations), the action adds track BE. **Exception**: If indirect via C-D-E, remove track DE instead.
