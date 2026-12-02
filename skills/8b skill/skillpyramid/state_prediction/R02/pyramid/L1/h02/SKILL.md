---
name: state-prediction-r02-h02
description: |
  Skill: Button Press Toggles Track Between Assigned Pair
---

### Skill: Button Press Toggles Track Between Assigned Pair  
**Applicability**: When a button (K1, K2, or K3) is pressed, it toggles the existence of the track between the two stations specified in `inspection_pairs`. The classification of the pair (direct/indirect/disconnected) before the press depends on whether the track exists and the connectivity via other routes.  

**Supported Rules**:  
1. **Toggle Effect**: Pressing a button adds the track if absent or removes it if present.  
   - Example: Pressing **K1** (AB) adds AB if absent, removes it if present.  
2. **Classification Before Press**:  
   - **Direct**: Track exists between the pair.  
   - **Indirect**: No direct track, but a path exists through other stations.  
   - **Disconnected**: No path exists (even via other stations).  

**Observations from Trajectory H02**:  
- **K1 (AB)**:  
  - Initial state: AB is absent → **indirect** (connected via AE → BE).  
  - After pressing: AB is added → **direct**.  
- **K2 (CD)**:  
  - Initial state: CD is absent → **disconnected** (no path between C and D).  
  - After pressing: CD is added → **direct**.  
- **K3 (BE)**:  
  - Initial state: BE is present → **direct**.  
  - After pressing: BE is removed → **disconnected** (no path between B and E).  

**Unresolved Cases**:  
- If multiple indirect paths exist (e.g., A-B-C-D vs. A-C-D), the classification remains **indirect** even if the direct track is absent.  
- If a track is removed and no alternative paths exist, the pair becomes **disconnected**.  

**Example**: In the initial state of H02, AB is **indirect** (connected via AE → BE), but pressing K1 makes it **direct**. This confirms the toggle effect and the role of indirect connectivity.

## Workflow  
[reuse skill: track-toggle-and-connectivity-classification | when: button press | provides: track toggle + connectivity classification]  
1. **Receive Button Input**: Identify the pressed button (K1, K2, or K3) and its assigned station pair.  
2. **Query Current State**: Retrieve `inspection_pairs`, `current_tracks`, and the button identifier.  
3. **Execute Toggle**: The referenced skill handles track addition/removal based on pre-press state.  
4. **Classify Relationship**: The referenced skill evaluates connectivity (direct/indirect/disconnected) before the toggle.  

## Verification  
- Confirm the track's presence/absence after toggling.  
- Validate connectivity via BFS/DFS for indirect paths.  

## Constraints / Guardrails  
- Only modifies the track specified in `inspection_pairs`.  
- Classification depends solely on the map state **before** the toggle.  
- Assumes undirected, unique tracks (no parallel connections).  

## Output  
- Updated track state (added/removed).  
- Classification result: "direct", "indirect", or "disconnected".
