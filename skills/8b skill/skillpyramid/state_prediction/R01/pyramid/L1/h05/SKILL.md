---
name: state-prediction-r01-h05
description: |
  Skill: Button Edit Rules with Reuse of Track Connectivity Checker
---

### Skill: Button Edit Rules with Reuse of Track Connectivity Checker

**Supported Rules**  
- **Button K1 (AB):** Toggles the presence of track AB.  
- **Button K2 (CD):** Toggles the presence of track CD.  
- **Button K3 (BE):** Toggles the presence of track BE.  

**Applicability**  
- Each button press modifies **only the track between its inspection pair** (AB, CD, or BE).  
- The effect of a button press is to **add** the track if it is absent or **remove** it if it is present.  

**Relationship Classification Before Press**  
- **Direct:** The inspection pair’s track exists.  
- **Indirect:** The stations are connected via other tracks (even if the inspection pair’s track is absent).  
- **Disconnected:** No route connects the stations (inspection pair’s track is absent and no alternative path exists).  

**Unresolved Case**  
- If the inspection pair’s track is absent but alternative routes exist, the relationship is **indirect**, not disconnected. However, this depends on the current map state and cannot be determined solely from the inspection pair.  

**Example of Indirect Connection**  
If the map had tracks AC and CE (but not BE), pressing K3 (BE) would not connect B and E directly, but B and E would still be indirectly connected via A and C.  

**Workflow**  
1. [reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: direct/indirect/disconnected classification]  
2. Apply button press to toggle the inspection pair’s track.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data (e.g., no BFS/DFS logic).  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- **Direct**: Track exists between the inspection pair.  
- **Indirect**: Track is absent but stations are connected via other tracks.  
- **Disconnected**: Track is absent and no alternative routes exist.
