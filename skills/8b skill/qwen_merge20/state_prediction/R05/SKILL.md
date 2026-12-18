

```markdown
# Skill: Button Action Rules for Track Map Manipulation

## Application Procedure
1. **Determine Pre-Press Relationship** for the inspection pair (AB, CD, BE):
   - **Direct**: Track exists between the pair.
   - **Indirect**: No direct track, but stations are connected via other tracks.
   - **Disconnected**: No route connects the stations.
2. **Apply Button Action** based on the inspection pair and relationship:
   - **K1 (AB)**:
     - Direct → Remove AB.
     - Indirect → Remove AC.
     - Disconnected → Add AB.
   - **K2 (CD)**:
     - Direct → Remove CD.
     - Indirect → Remove BD.
     - Disconnected → Add CD.
   - **K3 (BE)**:
     - Direct → Remove BE.
     - Indirect → Remove CE.
     - Disconnected → Add BE.
3. **Update Track Map** by toggling the specified track (add/remove) while preserving other tracks.

## Conditional Rules
- **K1 (AB)**:
  - If AB exists (direct), remove it.
  - If AB is absent but A-B is indirectly connected (via C/D), remove AC.
  - If A-B is disconnected, add AB.
- **K2 (CD)**:
  - If CD exists (direct), remove it.
  - If CD is absent but C-D is indirectly connected (via A/B), remove BD.
  - If C-D is disconnected, add CD.
- **K3 (BE)**:
  - If BE exists (direct), remove it.
  - If BE is absent but B-E is indirectly connected (via C/D), remove CE.
  - If B-E is disconnected, add BE.

## Unresolved Cases
- **Indirect Connection Variability**: The exact track removed when the relationship is indirect (e.g., AC for K1, BD for K2, CE for K3) depends on the initial map state, which is not explicitly defined in the problem. This may lead to inconsistencies in edge cases.
- **State-Dependent Behavior**: Some sources suggest that button actions may affect non-inspection-pair tracks (e.g., K1 adding DE) under specific conditions. These cases are not fully resolved and require further validation.
- **Trajectory Conflicts**: Discrepancies in the trajectory (e.g., K2 adding BC instead of CD) highlight potential errors or untested rules. The skill assumes the rules apply as described unless contradicted by explicit evidence.

## Example
**Initial Map**: `["AC", "AE", "BD", "CD", "CE"]`  
**Press K1 (AB)**:
- Pre-press relationship: Indirect (A-B connected via C-D).
- Action: Remove AC.
- Updated Map: `["AE", "BD", "CD", "CE"]`.

**Press K3 (BE)**:
- Pre-press relationship: Disconnected (no direct track, B-E not connected via other routes).
- Action: Add BE.
- Updated Map: `["AE", "BD", "CD", "CE", "BE"]`.

## Notes
- The skill assumes the same button and relationship always select the same edit, as per the problem statement.
- The rules prioritize observed patterns from trajectories (e.g., K1 removing AC for indirect connections) but acknowledge unresolved ambiguities.
- For new tasks, apply these rules and validate against the track map state to ensure consistency.
```