---
name: state-prediction-r01-h20
description: |
  Skill: Button Press Toggle Rule with reuse of track presence and connectivity checks
---

### Skill: Button Press Toggle Rule with Reuse

**Purpose**  
Determines the pre-press relationship (direct/indirect/disconnected) between an inspection pair before applying a button press, using a reusable track presence and connectivity checker.

**When to Use**  
- When evaluating the pre-press state of an inspection pair (e.g., AB, CD, BE)  
- Before applying a button press that toggles a track  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AB", "AC", "CD", "DE"])  
- Inspection pair (e.g., AB, CD, BE)  
- Button action (e.g., K1, K2, K3)  

**Workflow**  
1. **Check Pre-Press Relationship**:  
   - [reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: direct/indirect/disconnected classification]  
   - Use the checker's output to determine the relationship before the button press.  
2. **Apply Button Action**:  
   - Toggle the track for the inspection pair (add/remove based on current presence).  
3. **Post-Press Analysis**:  
   - Use the pre-press relationship classification to predict the resulting map state.  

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

**Example from Trajectory H20**:  
- **K2 (CD)**: Before pressing, CD is present (direct). Pressing K2 removes CD.  
- **K3 (BE)**: Before pressing, BE is present (direct). Pressing K3 removes BE.  
- **K1 (AB)**: Before pressing, AB is absent. A-E-B (via AE and BE) provides an indirect route (indirect).  

**Unresolved Cases**:  
- If the inspection pair's track is absent and no indirect routes exist (e.g., isolated stations), the relationship is **disconnected**. This requires verifying all possible indirect paths in the current map.
