---
name: state-prediction-tk08-h05
description: |
  **Skill:**
---

**Skill:**  
From trajectory H05, the following valve-behavior rules are supported:  
- **V3 (C-D):** When C is **LOW** relative to D (C < D), apply `[-1, 0, -1, +1]` (A↓, C↓, D↑).  
- **V1 (A-B):** When A is **HIGH** relative to B (A > B), apply `[0, +1, 0, 0]` (B↑). When A equals B, apply `[+1, -1, -1, 0]` (A↑, B↓, C↓).  
- **V2 (B-C):** When B is **HIGH** relative to C (B > C), apply `[-1, +1, -1, 0]` (A↓, B↑, C↓).  

**Observations:**  
- These rules align with the steps in H05, where each valve action matched the inferred delta for its comparison case.  
- **Unresolved cases** include other comparison scenarios (e.g., V1 when A < B, V2 when B < C, V3 when C > D), which were not tested in this trajectory.  

**Note:** The evidence confirms these specific rules but does not exclude alternative behaviors for untested cases.
