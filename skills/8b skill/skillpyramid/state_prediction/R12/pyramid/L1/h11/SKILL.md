---
name: state-prediction-r12-h11
description: |
  Toggles the track between inspection pair stations using relationship checks for classification
---

### Toggle Track Between Inspection Pair Stations

**Purpose**  
Toggle the presence of a track between the stations specified in `inspection_pairs` while using relationship checks to determine pre- and post-action station connections.

**When to Use**  
- When a button press toggles track presence between two stations  
- When assessing the impact of track toggles on station relationships  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  
- Button press action (e.g., "K1", "K2", "K3")  

**Workflow**  
1. [reuse skill: track-relationship-checker | when: pre-toggle check | provides: current relationship classification]  
   - Evaluate the current relationship (direct/indirect/disconnected) between the inspection pair stations.  
2. Toggle the track between the stations in `inspection_pairs`:  
   - If the track exists, remove it.  
   - If the track does not exist, add it.  
3. [reuse skill: track-relationship-checker | when: post-toggle check | provides: updated relationship classification]  
   - Re-evaluate the relationship after the toggle to confirm the new state.  

**Verification**  
- Confirm the track presence is toggled correctly.  
- Validate that the relationship classification matches the updated map state.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Only toggles the track between the stations in `inspection_pairs`.  
- Requires a complete and accurate map state for reliable classification.  

**Output**  
- Updated track state after the toggle  
- Pre- and post-toggle relationship classifications (direct/indirect/disconnected)
