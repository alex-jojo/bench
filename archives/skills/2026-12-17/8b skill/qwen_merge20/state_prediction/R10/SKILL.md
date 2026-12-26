

```markdown
# Button Press Effects and Relationship Classification Skill

## Application Procedure
1. **Identify the Button and Inspection Pair**: Determine which button (K1, K2, or K3) is pressed and its assigned inspection pair (AB, CD, or BE).
2. **Check Initial Track Map**: Start with the initial track configuration `["AD", "AE", "BC", "DE"]`.
3. **Classify Pre-Press Relationship**:
   - **Direct**: The inspection pair's track (e.g., AB for K1) exists in the initial map.
   - **Indirect**: The inspection pair's track does not exist, but there is a path via other tracks (e.g., A-D-C-B for AB).
   - **Disconnected**: The inspection pair's track does not exist, and no indirect path exists.
4. **Apply Toggle Rule**: Pressing the button toggles the inspection pair's track (adds if absent, removes if present).
5. **Handle Unresolved Cases**: If the button affects non-inspection-pair tracks (e.g., K3 removing AD when BE is disconnected), treat this as an untested possibility.

## Conditional Rules
- **K1 (AB)**:
  - **Pre-Press Relationship**:
    - If AB is absent and A-B has an indirect path (A-D-C-B), classify as **indirect**.
    - If AB is absent and no indirect path exists, classify as **disconnected**.
  - **Action**: Toggle AB (add if absent, remove if present).
- **K2 (CD)**:
  - **Pre-Press Relationship**:
    - If CD is absent and no indirect path exists (C-B and D-E are disconnected), classify as **disconnected**.
  - **Action**: Toggle CD (add if absent, remove if present).
- **K3 (BE)**:
  - **Pre-Press Relationship**:
    - If BE is absent and no indirect path exists (B-C, C not connected to D/E), classify as **disconnected**.
  - **Action**: Toggle BE (add if absent, remove if present).
  - **Unresolved Case**: If BE is disconnected, pressing K3 may remove AD (observed in some trajectories, but not explicitly defined).

## Unresolved Cases
- **K3's Indirect Effects**: Pressing K3 when BE is disconnected may remove AD instead of toggling BE. This is an untested possibility and may stem from data inconsistencies or unmodeled interactions.
- **Indirect Path Detection**: The skill assumes indirect paths are determined by existing tracks (e.g., A-D-C-B for AB). However, no explicit rules define how to compute indirect paths in all cases.
- **Edge Cases**: If the inspection pair's track is absent and no indirect path exists, the relationship is **disconnected**, but the button may still affect other tracks (e.g., K3 removing AD).

## Example
- **Initial Tracks**: `["AD", "AE", "BC", "DE"]`
- **K1 (AB)**:
  - Pre-Press Relationship: **Indirect** (A-D-C-B)
  - Action: Add AB
  - Resulting Tracks: `["AB", "AD", "AE", "BC", "DE"]`
- **K2 (CD)**:
  - Pre-Press Relationship: **Disconnected**
  - Action: Add CD
  - Resulting Tracks: `["AD", "AE", "BC", "CD", "DE"]`
- **K3 (BE)**:
  - Pre-Press Relationship: **Disconnected**
  - Action: Add BE (or remove AD, per unresolved case)
  - Resulting Tracks: `["AD", "AE", "BC", "DE", "BE"]` or `["AD", "AE", "BC", "DE"]` (if AD is removed)

## Notes
- The skill assumes the toggle rule applies to the inspection pair's track unless explicitly contradicted by trajectory data.
- Unresolved cases (e.g., K3 removing AD) should be treated as tentative hypotheses requiring further validation.
- Indirect relationships are determined by existing tracks, not by the presence of the inspection pair's track.
```