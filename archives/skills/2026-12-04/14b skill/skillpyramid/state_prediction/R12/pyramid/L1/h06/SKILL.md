---
name: state-prediction-r12-h06
description: |
  Provisional Skill for Instance H06 with CD toggle reuse
---

### Provisional Skill for Instance H06

**Supported Rules:**
- **K2 (CD)**: [reuse skill: toggle-cd-track-based-on-relationship | when: K2 pressed | provides: CD track toggle]
- **K1 (AB)**: Toggles the AB track. Confirmed in step 3 (removed AB when present) and implies it would add AB if absent.
- **K3 (BE)**: Adds a track involving **D** (AD or BD) when BE is **disconnected** or **indirect**.  
  - In step 2, BE was **directly connected** (BE present), but AD was added. This contradicts the rule, suggesting an untested possibility.  
  - In step 6, BE was **disconnected** (BE absent), and BD was added. This supports the rule.  
  - In step 5, BE was **disconnected**, but no track was added (possibly due to prior changes or incomplete testing).  

**Unresolved Cases:**  
- The effect of **K3 (BE)** when BE is **directly connected** (step 2) is ambiguous. The addition of AD may be unrelated to the BE pair or a novel effect.  
- The exact condition for K3 to add **AD** vs. **BD** remains unclear (e.g., station adjacency or other contextual factors).  

**Applicability:**  
- K2 and K1 actions are well-supported by trajectory evidence.  
- K3's behavior is partially supported (adds D-tracks when BE is disconnected) but requires further testing to confirm consistency.  

**Citations:**  
- K2 toggles CD: Steps 1 (H06-1), 4 (H06-4).  
- K1 toggles AB: Step 3 (H06-3).  
- K3 adds D-tracks: Steps 6 (H06-6), with uncertainty in step 2 (H06-2).  

**Untested Possibility:**  
- K3 may add a track between D and a station connected to the BE pair (e.g., A or B) when BE is disconnected. This hypothesis is consistent with step 6 (BD added) but requires validation.
