

```markdown
# Skill: Toggle Track Between Inspection Pair Stations

## Supported Rules
- **Rule K1 (AB)**: Toggles the track between A and B.
- **Rule K2 (CD)**: Toggles the track between C and D.
- **Rule K3 (BE)**: Toggles the track between B and E.

## Applicability
- **Direct**: If the track between the inspection pair stations is present in the pre-press map.
- **Indirect**: If the track is absent but there exists a path through other stations (e.g., A-B-D-E for BE via BD and AD).
- **Disconnected**: If the track is absent and no indirect path exists.

## Unresolved Cases
- **Ambiguous Indirect Paths**: Trajectories like H09 (initial AB) show disconnected BE but add DE, suggesting potential for indirect routes via other tracks. Further evidence required to confirm if indirect paths are always detectable.

## Example Trajectories
- **H01**: Before K2 (CD), CD is present → **direct**.
- **H02**: Before K3 (BE), BE is absent and no indirect path → **disconnected**.
- **H09**: Before K3 (BE), BE is absent and no indirect path → **disconnected**.
- **H14**: Before K2 (CD), CD is absent but indirect path via BD and AD exists → **indirect**.

## Conclusion
The skill relies on toggling the inspection pair's track and assessing connectivity via existing tracks. Indirect paths require verifying alternative routes through other stations.
```