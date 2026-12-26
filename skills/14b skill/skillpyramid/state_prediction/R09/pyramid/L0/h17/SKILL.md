---
name: state-prediction-r09-h17
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Skill:**  
- **K1 (AB):**  
  - *If the relationship between A and B is indirect* (connected via other stations), **add AB**.  
  - *Evidence:* Step 4 of H17 (before: A-B disconnected via C-E; after: AB added).  

- **K2 (CD):**  
  - *If the relationship between C and D is direct* (track CD exists), **remove CD**.  
  - *Evidence:* Step 1 of H17 (before: CD present; after: CD removed).  

- **K3 (BE):**  
  - *If the relationship between B and E is disconnected* (no path exists), **add BE**.  
  - *Evidence:* Step 3 of H17 (before: B-E disconnected; after: BE added).  
  - *If the relationship is indirect* (path exists via other stations), **remove a track** (e.g., AD in step 2 of H17).  
  - *Unresolved:* The specific track to remove when the relationship is indirect is not uniquely determined by the inspection pair alone (e.g., AD was removed in step 2, but other tracks could also be valid targets).  

**Unresolved Cases:**  
- For K3, the exact track to remove during an indirect relationship is not fully specified. The example shows AD was removed, but this may depend on the current map configuration (e.g., tracks adjacent to the inspection pair's stations).  

**Applicability:**  
- Rules for K1 and K2 are fully supported by H17.  
- K3's rule for disconnected relationships is fully supported, but the indirect case requires further data to generalize.
