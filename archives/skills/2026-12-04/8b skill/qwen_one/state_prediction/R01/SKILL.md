

```markdown
# Track Relationship Skill for Button Presses

## Supported Rules
1. **Direct Connection**: If the direct track between the button's assigned stations exists in the current map.
2. **Indirect Connection**: If the direct track is absent but stations are connected through other tracks.
3. **Disconnected**: If no route (direct or indirect) exists between the button's assigned stations.

## Applicability
- **K1 (AB)**: Check for AB track or paths via C/D/E.
- **K2 (CD)**: Check for CD track or paths via A/B/E.
- **K3 (BE)**: Check for BE track or paths via A/C/D.

## Unresolved Cases
- **Ambiguous Connectivity**: When multiple paths exist but the button's effect alters tracks not directly involved (e.g., K3 in H02 removes DE, affecting indirect routes). Requires manual verification of track states.

## Example Trajectories
- **H01 (K3: BE)**: Direct (BE present) → removed, resulting in disconnected.
- **H02 (K3: BE)**: Indirect (B→C→D→E) → pressed K3 (adds BE), but DE removal disrupts indirect path.
- **H15 (K3: BE)**: Indirect (B→E via D) → pressed K3 (adds BE), direct connection established.

## Skill Logic
For any button press:
1. **Check Direct Track**: Is the track between the button's stations present?
   - Yes → Direct.
   - No → Proceed to step 2.
2. **Check Indirect Path**: Are there other tracks forming a route between the stations?
   - Yes → Indirect.
   - No → Disconnected.
```