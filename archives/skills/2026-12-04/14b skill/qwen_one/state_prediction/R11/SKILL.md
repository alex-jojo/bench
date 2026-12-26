

```markdown
### Skill: Toggle Track Between Inspection Pair

**Rule**: Pressing a button toggles the track between the stations in its inspection pair. If the track exists, it is removed; if it does not exist, it is added. This applies to all buttons:
- **K1 (AB)**: Toggles the AB track.
- **K2 (CD)**: Toggles the CD track.
- **K3 (BE)**: Toggles the BE track.

**Applicability**: This rule holds across all trajectories where the button press directly affects the inspection pair's track (e.g., H01, H03, H13, H18). For example:
- In **H01**, pressing K2 removes CD (present) and later adds it (absent).
- In **H18**, pressing K3 adds BE (absent) to achieve the goal.

**Unresolved Cases**:
- **H02, Step 1**: Pressing K3 (BE) when BE is absent and B-E are indirectly connected via C does not add BE, contradicting the toggle rule. This may indicate an exception when the pair is already connected (direct or indirect).
- **H01, Step 2**: Pressing K3 (BE) adds AE instead of BE, suggesting a potential error in data or a rule involving a different track. This inconsistency requires further investigation.

**Conclusion**: The primary rule is toggling the inspection pair's track. Exceptions may arise when the pair is already connected or when unrelated tracks are modified, but these cases remain unresolved.
```