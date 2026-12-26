---
name: state-prediction-r05-h17
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Skill:**  
- **K2 (CD)**:  
  - If the relationship between C and D is **direct** (track CD exists), pressing K2 **removes CD** (e.g., step 1 of H17).  
  - If the relationship is **indirect** (C and D connected via other stations, e.g., A-E-D), pressing K2 **adds BC** (e.g., step 2 of H17).  
- **K3 (BE)**:  
  - If the relationship between B and E is **indirect** (no direct track BE), pressing K3 **adds BE** (e.g., step 3 of H17).  
  - If the relationship is **direct** (track BE exists), pressing K3 **removes BD** (e.g., step 5 of H17).  
- **K1 (AB)**:  
  - If the relationship between A and B is **indirect** (e.g., connected via C or E), pressing K1 **removes AC** (e.g., step 4 of H17).  

**Unresolved Cases**:  
- The logic for selecting specific tracks (e.g., BC for K2, BD for K3) is not fully explained by the inspection pair or relationship alone. These edits may depend on other contextual factors (e.g., existing connections).  
- The rule for K1 (removing AC when AB is indirect) is only observed once and may not generalize.  

**Evidence**:  
- Trajectory H17 confirms the above rules for K2, K3, and K1.  
- No conflicting examples are observed in the provided data.  

**Applicability**:  
- These rules apply to the specific trajectory H17 and its observed transitions. Further data would be needed to confirm generalizability.
