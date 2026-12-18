

```markdown
# Button Press Effects and Relationship Classification Skill

## Application Procedure
1. **Identify the Button and Inspection Pair**: Determine which button (K1, K2, K3) is pressed and its corresponding inspection pair (AB, CD, BE).
2. **Determine Pre-Press Relationship**: 
   - **Direct**: Track between the inspection pair exists in the initial map.
   - **Disconnected**: Track is absent and no indirect route exists between the stations.
   - **Indirect**: Track is absent but stations are connected via other tracks (e.g., A-E-B for BE).
3. **Apply the Button's Effect**: 
   - The button toggles the presence of the inspection pair's track.
   - If the track is present, it is removed (disconnected becomes disconnected or indirect).
   - If the track is absent, it is added (disconnected becomes direct or indirect).
4. **Update the Track Map**: Reflect the toggle in the track list.
5. **Handle Unresolved Cases**: 
   - If the button's effect deviates from the inspection pair (e.g., K3 removes AD), treat this as an **untested possibility** and document it as an exception.

## Conditional Rules
### K1 (AB)
- **Toggles AB**.
- **Pre-Press Relationship**:
  - **Direct**: AB exists (e.g., initial map has AB).
  - **Disconnected**: AB is absent and no indirect route (e.g., A-E-B, A-D-B).
- **Effect**: 
  - If AB is present → remove AB (disconnected or indirect).
  - If AB is absent → add AB (direct or indirect).

### K2 (CD)
- **Toggles CD**.
- **Pre-Press Relationship**:
  - **Direct**: CD exists (e.g., initial map has CD).
  - **Disconnected**: CD is absent and no indirect route (e.g., C-B-D, C-E-D).
- **Effect**: 
  - If CD is present → remove CD (disconnected or indirect).
  - If CD is absent → add CD (direct or indirect).

### K3 (BE)
- **Toggles BE**.
- **Pre-Press Relationship**:
  - **Direct**: BE exists (e.g., initial map has BE).
  - **Disconnected**: BE is absent and no indirect route (e.g., B-D-E, B-A-E).
- **Effect**: 
  - If BE is present → remove BE (disconnected or indirect).
  - If BE is absent → add BE (direct or indirect).

## Unresolved Cases
- **K3 (BE) Exception**: 
  - In some trajectories, pressing K3 removes AD when BE is disconnected. This is an **untested possibility** and not part of the general rule. Document this as a potential side effect but prioritize the primary rule of toggling BE.
- **Indirect Routes**: 
  - The skill assumes indirect routes (e.g., A-E-B for BE) are not explicitly tracked. Relationships are classified based solely on the presence of the inspection pair's track.

## Example
### Initial Tracks: ["AD", "AE", "BC", "DE"]
- **K1 (AB)**: 
  - Pre-press: AB is absent, no indirect route → **Disconnected**.
  - Effect: Add AB → New Tracks: ["AD", "AE", "AB", "BC", "DE"].
- **K3 (BE)**: 
  - Pre-press: BE is absent, no indirect route → **Disconnected**.
  - Effect: Add BE → New Tracks: ["AD", "AE", "BE", "BC", "DE"].

## Notes
- **General Rule**: Buttons toggle their inspection pair's track. 
- **Exceptions**: Anomalies like K3 removing AD are noted but not assumed unless explicitly observed.
- **Terminal Reward**: Success is determined by the goal (e.g., achieving a specific track configuration) within the action budget.
```