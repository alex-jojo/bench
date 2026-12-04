---
name: state-prediction-r12-h10
description: |
  Provisional Skill for Instance with CD Toggle Reuse
---

### Provisional Skill for Instance

**Skill:**  
- **K1 (AB):** When pressed, adds the track **AE** if not present.  
- **K2 (CD):** When pressed, [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: CD track toggle]  
- **K3 (BE):** When pressed, toggles the track **BD** (adds if absent, removes if present).  

**Observations from Trajectory H10:**  
- **Step 1 (K1):** Pressing K1 (AB) added **AE** (not AB), suggesting the button may affect a different track.  
- **Step 2 (K2):** Pressing K2 (CD) now delegates to the shared CD toggle skill, which handles adding/removing CD based on relationship state.  
- **Step 3 (K3):** Pressing K3 (BE) added **BD** (not BE), indicating a mismatch between inspection pair and action.  
- **Step 4 (K3):** Pressing K3 again removed **BD**, confirming toggling behavior for BD.  

**Supported Rules:**  
- **K2** reliably delegates to the shared CD toggle skill, which handles adding/removing CD based on relationship state.  
- **K3** toggles **BD**, but this does not align with its inspection pair (BE).  
- **K1** adds **AE**, unrelated to its inspection pair (AB).  

**Caveats:**  
- The skill assumes the observed effects for K1 and K3 are correct despite the inspection pair mismatch. Further evidence is needed to confirm if this is a data error or a hidden rule.  
- **K1** and **K3** may have alternate mappings or conditional logic not captured by the inspection_pairs.  

**Trajectory Evidence:**  
- **H10:** Confirms K2’s delegation to the CD toggle skill and K3’s toggling of BD.  
- **K1’s behavior** remains unexplained by the inspection pair.
