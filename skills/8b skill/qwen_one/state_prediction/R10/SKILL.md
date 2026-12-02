

```markdown
# Skill: Determine Relationship Between Assigned Pair Before Button Press

## Supported Rules
1. **Direct**: If the direct track between the pair (as per `inspection_pairs`) exists in the current map.
2. **Indirect**: If no direct track exists but the stations are connected through other tracks.
3. **Disconnected**: If no direct or indirect path exists between the stations.

## Applicability
- **Direct**: Check if the track (e.g., AB for K1) is explicitly present in the `before` state.
- **Indirect**: If the pair is not directly connected, verify connectivity via intermediate stations (e.g., B-E via D in H17).
- **Disconnected**: If no path exists (e.g., B and E in H01, H06, or H11).

## Unresolved Cases
- **Ambiguous Paths**: When multiple indirect paths exist (e.g., A-B via C and D), the rule still classifies as indirect.
- **Dynamic Track Changes**: The rule assumes the `before` state is static, but subsequent steps may alter connectivity.

## Examples from Trajectories
- **H01 (K3: BE)**: Before state has no BE track or path → **Disconnected**.
- **H17 (K3: BE)**: B connected to D, E connected to D → **Indirect**.
- **H19 (K2: CD)**: Direct track CD exists → **Direct**.
- **H06 (K3: BE)**: No BE track or path → **Disconnected**.

## Citation
Trajectories H01, H06, H11 (disconnected), H17 (indirect), and H19 (direct) validate the rule across different states.
```