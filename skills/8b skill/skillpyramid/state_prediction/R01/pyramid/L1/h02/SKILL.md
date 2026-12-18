---
name: state-prediction-r01-h02
description: |
  Skill: Button Press Effects Based on Trajectory Observations with Track Analysis
---

### Skill: Button Press Effects Based on Trajectory Observations

**Rules:**
- **K1 (AB):** Toggles the AB track. If present, removes it; if absent, adds it.  
- **K2 (CD):** Toggles the CD track. If present, removes it; if absent, adds it.  
- **K3 (BE):** Toggles the BE track. If present, removes it; if absent, adds it.  

**Applicability:**  
- **K1, K2, K3** always toggle their respective tracks.  
- **Pre-press relationships:**  
  [reuse skill: track-presence-and-connectivity-checker | when: inspecting station pairs | provides: direct/indirect/disconnected classification]  

**Unresolved Cases:**  
- **K3 (BE):** The first step in the trajectory shows BE being removed, but the initial tracks do not include BE. This suggests a possible inconsistency in the trajectory or an untested rule where pressing K3 might remove a different track (e.g., DE), though this contradicts the problem's stated behavior.  

**Observations from Trajectory H02:**  
- **Step 1:** Pressing K3 (BE) removes BE (contradicts initial absence).  
- **Step 2:** Pressing K2 (CD) removes CD (CD was present).  
- **Step 3:** Pressing K1 (AB) removes AB (AB was absent, so this step contradicts the rule).  
- **Step 4:** Pressing K1 (AB) adds AE (unrelated to AB, suggesting an untested rule).  

**Conclusion:**  
The provided trajectory indicates that button presses toggle their respective tracks, but the observed outcomes (e.g., removing BE when absent) suggest possible inconsistencies or untested edge cases. The skill assumes standard toggle behavior for K1-K3, but the trajectory may contain errors or unexplained effects.

**Workflow**  
1. **Inspect Pre-Press Relationship:**  
   Use the track-presence-and-connectivity-checker to classify the inspection pair as direct, indirect, or disconnected based on current track configuration.  
2. **Apply Button Press:**  
   Toggle the specified track (AB, CD, or BE) according to the rule.  
3. **Post-Press Analysis:**  
   Re-evaluate connectivity using the same checker to determine new relationships.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data (e.g., no BFS/DFS logic).  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- Updated track configuration after the button press.  
- Classification of pre- and post-press relationships for the inspection pair.
