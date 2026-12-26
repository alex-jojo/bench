---
name: state-prediction-r02-h17
description: |
  Skill for Instance `H17`
---

### Skill for Instance `H17`

**Supported Rules:**
- **K1 (AB):** Adds the AB track if it is not present.  
  - Observed in **step 5** of `H17`: Before pressing K1, AB was absent. After pressing, AB was added.  
  - Contradicted in **step 1** (K1 removed CE, unrelated to AB), but this may reflect an untested edge case or error in the trajectory.  
- **K3 (BE):** Adds the BE track if it is not present.  
  - Observed in **step 2** of `H17`: Before pressing K3, BE was absent. After pressing, BE was added.  
  - Contradicted in **step 4** (K3 removed AE, unrelated to BE), suggesting untested behavior.  

**Unresolved Cases:**
- **K2 (CD):** No consistent pattern in `H17`.  
  - In **step 3**, pressing K2 added BC (not CD), which does not align with the inspection pair. This suggests the effect of K2 is untested or depends on unobserved conditions.  
- **K1 and K3:** Inconsistencies in **steps 1, 4, and 6** (e.g., K1 removing CE, K3 removing AE) remain unexplained. These may be untested or require additional data to resolve.  

**Applicability:**
- The rules for K1 and K3 apply **only when the inspection pair is absent** (e.g., add AB/BE).  
- Other scenarios (e.g., removing tracks, toggling) are **untested** in this trajectory and cannot be generalized.  

**Citations:**
- **K1:** `H17` step 5 (adds AB), step 1 (removes CE, untested).  
- **K3:** `H17` step 2 (adds BE), step 4 (removes AE, untested).  
- **K2:** `H17` step 3 (adds BC, unrelated to CD).  

**Conclusion:**  
Pressing K1 or K3 adds their respective inspection pair (AB or BE) if absent. Other effects (e.g., removal, toggling) remain untested in this trajectory.
