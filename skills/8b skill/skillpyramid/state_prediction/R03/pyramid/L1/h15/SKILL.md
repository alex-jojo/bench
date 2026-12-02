---
name: state-prediction-r03-h15
description: |
  Determines connectivity classification (direct/indirect/disconnected) for inspection-pair stations after applying track-toggle-mechanism
---

### Skill: Connectivity Classification

**Purpose**  
Classifies the relationship between stations in an inspection pair as direct, indirect, or disconnected after toggling the assigned track.

**When to Use**  
- After a button press (K1, K2, or K3) modifies the track for its assigned pair (AB, CD, or BE).  
- To evaluate how the toggle affects connectivity between the pair’s stations.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (e.g., presence/absence of AB, CD, BE).  
- The full map state, including indirect paths through other stations.  

**Workflow**  
1. [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle]  
2. Evaluate the updated map state:  
   - **Direct**: The track between the pair exists.  
   - **Indirect**: No direct track exists, but paths through other stations connect them.  
   - **Disconnected**: No paths (direct or indirect) exist.  

**Verification**  
- Confirm the track’s presence/absence has flipped after the button press.  
- Validate classification matches the updated map state, including indirect paths.  

**Constraints / Guardrails**  
- Only the track assigned to the pressed button is modified.  
- Classification depends on the full map state, including indirect connections.  
- Does not handle multi-button sequences or classification logic beyond the updated track.  

**Output**  
- The classification of the pair (direct/indirect/disconnected) after the toggle operation.
