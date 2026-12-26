---
name: state-prediction-r11-h01
description: |
  Provisional Skill
---

### Provisional Skill

**Rules Derived from Trajectory H01:**

1. **K1 (AB):**  
   - **If AB is direct (track AB exists):** Remove AB.  
   - **If AB is disconnected:**  
     - **If CD exists:** Remove CD.  
     - **If CD does not exist:** Add BE.  

2. **K2 (CD):**  
   - **If CD is direct (track CD exists):** Remove AD.  
   - **If CD is disconnected:** Add DE.  

3. **K3 (BE):**  
   - **If BE is disconnected:** Add AE.  
   - **If BE is direct (track BE exists):** Add AC.  

**Observations Supporting Rules:**  
- **K1** removes AB (step 3) when direct, removes CD (step 4) when AB is disconnected and CD exists, and adds BE (step 6) when AB is disconnected and CD is absent.  
- **K2** removes AD (step 1) when CD is direct, and adds DE (step 5) when CD is disconnected.  
- **K3** adds AE (step 2) when BE is disconnected, and adds AC (step 7) when BE is direct.  

**Unresolved Cases:**  
- The rule for **K1** when AB is disconnected and CD is absent (e.g., step 6) is supported, but no evidence confirms this is the only behavior.  
- No trajectory data tests **K3** when BE is indirect (e.g., connected via other stations).  

**Applicability:**  
These rules apply to the provided trajectory and are consistent with the observed edits. Other scenarios (e.g., K3 with BE indirect) remain untested.
