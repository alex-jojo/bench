

```markdown
# Track Map Relationship Skill

## Supported Rules
1. **Direct Connection**: If the track between the pair (e.g., AB for K1) exists explicitly in the current map, classify as *direct*.
2. **Indirect Connection**: If no direct track exists but the stations are connected through other stations (e.g., A-B-C-E for BE), classify as *indirect*.
3. **Disconnected**: If no direct or indirect path exists between the pair, classify as *disconnected*.

## Applicability
- Applies to any button press (K1, K2, K3) based on the current track map before the action.
- Requires analyzing the existing tracks to determine connectivity.

## Unresolved Cases
- **Ambiguous Paths**: Cases where multiple indirect paths exist but the shortest or primary path is unclear (e.g., A-C-B vs. A-D-B for a pair).
- **Dynamic Updates**: Trajectories where the same button press affects different relationships due to evolving maps (e.g., K3 toggling BE in H01 vs. H09).

## Example Observations
- **H01 (K3: BE)**: Before pressing K3, BE is absent, but B is connected to C (BC), and C is connected to E (CE). → *Indirect*.
- **H09 (K1: AB)**: Before pressing K1, A is connected to E (AE), and B is connected to C (BC), but no path exists between A and B. → *Disconnected*.
- **H02 (K2: CD)**: Before pressing K2, CD is explicitly present. → *Direct*.

## Skill Logic
For a given pair (e.g., AB), check:
1. Is the direct track present? → Direct.
2. If not, does a path exist via other stations? → Indirect.
3. If neither, → Disconnected.
```