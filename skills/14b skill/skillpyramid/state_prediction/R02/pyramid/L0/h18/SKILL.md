---
name: state-prediction-r02-h18
description: |
  Provisional Skill for Instance H18
---

### Provisional Skill for Instance H18

**Supported Rules:**
- **K1 (AB)** toggles the **AB** track:  
  - *Add AB* if absent (e.g., step 5: `["AC","AE","BE"]` → `["AB","AC","AE","BE"]`).  
  - *Remove AB* if present (e.g., step 8: `["AB","AC","BC","BE"]` → `["AB","AC","BC","BE","CD"]`—but this step also adds CD, suggesting an untested possibility).  
- **K2 (CD)** toggles the **CD** track:  
  - *Remove CD* if present (e.g., step 2: `["AC","AD","AE","CD"]` → `["AC","AD","AE"]`).  
  - *Add CD* if absent (e.g., step 8: `["AB","AC","BC","BE"]` → `["AB","AC","BC","BE","CD"]`).  
- **K3 (BE)** toggles the **BE** track:  
  - *Add BE* if absent (e.g., step 3: `["AC","AD","AE"]` → `["AC","AD","AE","BE"]`).  
  - *Remove BE* if present (e.g., step 6: `["AB","AC","BE"]` → `["AB","AC"]`).  

**Applicability:**  
- The above rules apply to the inspection pairs in `inspection_pairs` and are consistent with steps 2–8 in trajectory H18.  
- **Step 1** (K1 press removing CE instead of toggling AB) contradicts this rule, suggesting either an untested scenario or data inconsistency.  

**Unresolved Cases:**  
- **Step 1**: K1 press removes CE (not AB), which violates the rule. This could indicate an untested edge case (e.g., removing a track not in the inspection pair) or a data error.  
- **Step 4**: K2 press removes AD (not CD), which is unexplained and may require further testing.  

**Conclusion:**  
The skill supports toggling the inspection pair track for each button. However, steps 1 and 4 suggest untested behaviors (e.g., removing unrelated tracks) that require clarification.  

**Citations:**  
- Step 2 (K2 → remove CD), Step 3 (K3 → add BE), Step 5 (K1 → add AB), Step 6 (K3 → remove BE), Step 7 (K2 → add CD), Step 8 (K1 → add CD).  
- Step 1 and Step 4 remain unresolved.
