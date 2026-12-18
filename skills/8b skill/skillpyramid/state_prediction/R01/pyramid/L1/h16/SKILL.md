---
name: state-prediction-r01-h16
description: |
  Skill: Button Action and Pre-Press Relationship with Reuse
---

### Skill: Button Action and Pre-Press Relationship  
**Rules:**  
- **K1 (AB):** Toggles the track AB.  
- **K2 (CD):** Toggles the track CD.  
- **K3 (BE):** Toggles the track BE.  

**Applicability:**  
- For any button press, the edit is to **toggle** the track corresponding to the inspection pair (add if absent, remove if present).  
- The **pre-press relationship** between the inspection pair stations is determined by:  
  - **Direct:** If the track exists in the map before the press.  
  - **Disconnected:** If the track does not exist and no alternate path connects the stations.  
  - **Indirect:** Only if an alternate route exists (e.g., via other tracks), but this is **not directly affected** by the button's action.  

**Workflow**  
1. [reuse skill: track-presence-and-connectivity-checker | when: pre-press relationship check | provides: direct/indirect/disconnected classification]  
2. Apply the button's toggle action to the inspection pair's track.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data (e.g., no BFS/DFS logic).  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- **Direct/Indirect/Disconnected**: Classified via the track-presence-and-connectivity-checker skill.  
- Updated track state after toggle operation.
