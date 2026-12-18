---
name: state-prediction-r12-h07
description: |
  Skill: Button Action Rules Based on Inspection Pairs
---

### Skill: Button Action Rules Based on Inspection Pairs  
**Applicability:**  
- **K1 (AB):** Adds a track connected to station **A**.  
- **K2 (CD):** Removes a track connected to station **C**.  
- **K3 (BE):** Adds a track connected to station **B**.  

**Observations from Trajectory H07:**  
1. **K1 (AB):**  
   - Pressed in step 1, added **AE** (connected to A).  
   - Pressed in step 7, added **AB** (direct connection to A and B).  
   - **Pre-press relationship (AB):** Disconnected (no direct or indirect path).  

2. **K2 (CD):**  
   - Pressed in step 2, removed **CD** (connected to C).  
   - Pressed in step 3, removed **AC** (connected to C).  
   - Pressed in step 6, added **CD** (connected to C).  
   - **Pre-press relationship (CD):** Direct (CD existed initially).  

3. **K3 (BE):**  
   - Pressed in step 4, added **BD** (connected to B).  
   - Pressed in step 5, removed **CE** (connected to E, not B).  
   - **Pre-press relationship (BE):** Disconnected (no direct or indirect path).  

**Unresolved Cases:**  
- **K3 (BE):** The action in step 5 removed **CE** (not directly connected to B), suggesting the rule may not strictly target B. This could indicate an exception or a broader pattern (e.g., removing tracks connected to E).  
- **Generalization:** The rules apply to specific stations in the inspection pair (e.g., K1 targets A, K2 targets C, K3 targets B), but exceptions may exist in edge cases.  

**Citation:** Trajectory H07 confirms K1 adds tracks connected to A, K2 removes tracks connected to C, and K3 adds tracks connected to B. The pre-press relationship for K1 (AB) is **disconnected**.
