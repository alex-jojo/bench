---
name: state-prediction-tk02-h07
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed trajectory establishes that each valve's four-tank changes depend on the comparison between its connected tanks. For **V1** (A-B):  
- **EQUAL** (A=B): A +1, B 0, C -1, D -1.  
- **HIGH** (A > B): A -1, B 0, C -1, D +1.  

For **V2** (B-C):  
- **HIGH** (B > C): B -1, C 0, A/D 0.  

For **V3** (C-D):  
- **LOW** (C < D): C -1, D 0, A/B 0.  

**Unresolved Cases:**  
- **V1** in **LOW** (A < B) is untested.  
- **V2** in **EQUAL** (B=C) or **LOW** (B < C) is untested.  
- **V3** in **EQUAL** (C=D) is untested.  

**Evidence:**  
- Trajectory H07 confirms V1’s behavior for EQUAL and HIGH, V2 for HIGH, and V3 for LOW.  
- No steps test other comparison outcomes, leaving these cases unresolved.  

**Applicability:**  
Rules apply only to the observed comparison states in the trajectory. Untested scenarios require further data.
