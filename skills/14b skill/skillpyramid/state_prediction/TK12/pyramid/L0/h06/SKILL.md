---
name: state-prediction-tk12-h06
description: |
  **Skill:**
---

**Skill:**  
When opening a valve, the following changes occur based on the comparison between connected tanks:  
- **V1 (A-B):** If A < B (LOW), subtract 1 from A and add 1 to C. (Observed in trajectory H06 steps 1 and 4.)  
- **V2 (B-C):** If B > C (HIGH), add 1 to A, subtract 1 from B, and subtract 1 from D. (Observed in trajectory H06 step 2.)  
- **V3 (C-D):** If C < D (LOW), add 1 to A and B, subtract 1 from C. (Observed in trajectory H06 step 3.)  

Unresolved cases: The effects of other comparison cases (e.g., V1 when A > B, V2 when B < C, V3 when C > D) are not tested in the provided trajectory and cannot be generalized from this data.  

**Trajectory Evidence:**  
- **H06** confirms the rules for V1 (LOW), V2 (HIGH), and V3 (LOW).  
- No evidence rules out alternative explanations for untested cases.
