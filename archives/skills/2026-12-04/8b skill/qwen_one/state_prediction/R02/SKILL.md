

```markdown
## Skill: Track Relationship Classification

### Rule
For a button press on pair `X-Y` (from `inspection_pairs`), classify the relationship **before** the press as:
1. **Direct**: If the track `X-Y` exists in the current map.
2. **Indirect**: If `X-Y` is not directly connected but there exists a path through other tracks.
3. **Disconnected**: If no path exists between `X` and `Y` (including direct or indirect).

### Applicability
- **Direct**: Always applies if the track exists.
- **Indirect/Disconnected**: Requires analyzing connectivity via other tracks. For example:
  - **Indirect**: Trajectory `H02` (K1: AB) had no direct AB track but connected via AE-BE.
  - **Disconnected**: Trajectory `H05` (K1: AB) had no path between A and B.

### Unresolved Cases
- **Ambiguity in Path Detection**: Trajectories like `H03` and `H10` involve complex maps where indirect paths may require deeper analysis (e.g., multiple hops or overlapping tracks).

### Examples
- **Indirect**: `H02` (K1: AB) → No direct AB, but A-E-B path exists.
- **Disconnected**: `H05` (K1: AB) → No direct AB, and no shared connections between A and B.
```