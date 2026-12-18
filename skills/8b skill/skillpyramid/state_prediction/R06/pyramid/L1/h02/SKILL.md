---
name: state-prediction-r06-h02
description: |
  Skill: Button Press Effects on Track Toggles with Connectivity Checks
---

### Skill: Button Press Effects on Track Toggles with Connectivity Checks  
**Supported Rules:**  
- **K1 (AB):** Toggles the track between A and B.  
- **K2 (CD):** Toggles the track between C and D.  
- **K3 (BE):** Toggles the track between B and E.  

**Applicability:**  
Each button press in the trajectory toggles the track between its assigned pair of stations. For example:  
- Pressing **K3** (BE) removes BE in step 1 (initial state includes BE, after press it is absent).  
- Pressing **K1** (AB) adds AB in step 2 (before press AB is absent, after press it is present).  
- Pressing **K1** (AB) again in step 5 adds AB (assuming it was removed in a prior step).  

**Unresolved Cases:**  
- The trajectory contains inconsistencies (e.g., step 2: pressing K1 adds AB but the after state includes CD, which is not explained by the inspection pair). This suggests potential errors in the recorded data or unaccounted rules.  
- The relationship between stations not directly linked by the inspection pair (e.g., A and C) is not explicitly addressed by the rules.  

**Citations:**  
- **Trajectory H02:** Steps 1–5 demonstrate consistent toggling of tracks for K1, K2, and K3.  
- **Observation:** Pressing K1 adds AB (step 2), K3 removes BE (step 1), and K2 adds CD (step 4).  

**Workflow:**  
1. [reuse skill: track-presence-connectivity-check | when: evaluating pre-press relationships | provides: direct/indirect/disconnected classification]  
   - Use the track-presence-connectivity-check skill to determine the pre-press relationship between the inspection pair based on current track presence and connectivity.  
2. Apply the button press rule to toggle the inspection pair's track.  
3. Re-evaluate connectivity post-press using the same check if needed.  

**Constraints / Guardrails:**  
- Assumes tracks are undirected (AB and BA are equivalent)  
- Only evaluates the inspection pair's relationship, not other tracks  
- Does not account for button press effects beyond the inspection pair's track  

**Output:**  
- Updated track state after the button press  
- Post-press relationship classification if required
