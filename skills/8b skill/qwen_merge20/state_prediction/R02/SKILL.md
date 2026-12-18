

```markdown
# Button Press Effect Skill for Track Map Prediction

## Application Procedure
1. **Identify the Button**: Determine which button (K1, K2, K3) is pressed based on the action.
2. **Determine Inspection Pair**: Use `inspection_pairs` to map the button to its assigned station pair (e.g., K1 → AB).
3. **Check Pre-Press Track State**: 
   - If the track between the inspection pair stations exists in the current map → **Direct** relationship.
   - If the track does not exist → **Disconnected** relationship (indirect connections via other tracks are not considered for this rule).
4. **Apply Toggle Rule**: 
   - If **Direct**: Remove the track (toggle to disconnected).
   - If **Disconnected**: Add the track (toggle to direct).
5. **Update Track Map**: Modify the map by adding/removing the inspection pair track. All other tracks remain unchanged.

## Conditional Rules
| Button | Inspection Pair | Pre-Press Relationship | Action | Post-Press Relationship |
|--------|------------------|-------------------------|--------|--------------------------|
| K1     | AB               | Direct                  | Remove AB | Disconnected             |
| K1     | AB               | Disconnected            | Add AB   | Direct                   |
| K2     | CD               | Direct                  | Remove CD | Disconnected             |
| K2     | CD               | Disconnected            | Add CD   | Direct                   |
| K3     | BE               | Direct                  | Remove BE | Disconnected             |
| K3     | BE               | Disconnected            | Add BE   | Direct                   |

## Unresolved Cases
- **Indirect Connections**: The rule assumes the pre-press relationship is based solely on the inspection pair track. If stations are connected via other tracks (e.g., A-C-B for AB), the relationship is still classified as **Disconnected** unless the direct track exists.
- **Anomalous Trajectory Steps**: 
  - Some trajectories (e.g., H05, H16) show edits affecting non-inspection-pair tracks (e.g., K2 removing AD instead of CD). These are considered potential errors or unobserved edge cases, but the core rule (toggle inspection pair track) remains valid.
  - K3 in H16 toggles DE instead of BE, but this is inconsistent with the inspection pair rule. The skill assumes the button always targets its inspection pair track unless explicitly contradicted by evidence.

## Example
If the current map includes `["AC", "AD", "AE", "CD", "CE"]` and K1 is pressed:
- **Inspection Pair**: AB (K1)
- **Pre-Press Relationship**: Disconnected (AB not present)
- **Action**: Add AB
- **Post-Press Map**: `["AC", "AD", "AE", "CD", "CE", "AB"]`

## Conclusion
The skill assumes buttons strictly toggle their inspection pair tracks. Pre-press relationships are determined by the direct track's presence. While anomalies in trajectories exist, the core rule is validated by majority evidence. Unresolved cases involve potential errors or untested interactions, but the toggle logic remains consistent.
```