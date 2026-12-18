---
name: track-presence-and-connectivity-checker
description: |
  Determines pre-press relationship (direct/indirect/disconnected) based on track presence and alternative connectivity
---

### Skill: Track Presence and Connectivity Checker

**Purpose**  
Classifies the relationship between two stations before a button press based on whether their direct track exists and if alternative paths are available.

**When to Use**  
- When evaluating the pre-press state of an inspection pair (e.g., AB, CD, BE)  
- Before applying a button press that toggles a track  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AB", "AC", "CD", "DE"])  
- Inspection pair (e.g., AB, CD, BE)  

**Workflow**  
1. **Check Direct Track**:  
   - If the inspection pair's track (e.g., AB) exists in the current map → **Direct**.  
2. **Check Alternative Paths**:  
   - If the track is absent, verify if stations are connected via other tracks (e.g., A-B via A-C-B).  
     - If connected via other tracks → **Indirect**.  
     - If no alternative routes exist → **Disconnected**.  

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

[reuse skill: track-presence-and-connectivity-checker | when: pre-press evaluation | provides: track presence and connectivity analysis]
