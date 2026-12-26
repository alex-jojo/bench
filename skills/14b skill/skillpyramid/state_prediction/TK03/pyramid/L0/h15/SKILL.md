---
name: state-prediction-tk03-h15
description: |
  **Skill:**
---

**Skill:**  
When **V1** is opened and **A > B** (HIGH), **A increases by 1**. When **V2** is opened and **B < C** (LOW), **B decreases by 1** and **C increases by 1**. When **V3** is opened and **C > D** (HIGH), **C decreases by 1**.  

**Evidence:**  
- Trajectory **H15** confirms these rules:  
  - **V1** (A > B) → [9,8,9,7] → [10,8,9,7] (A+1).  
  - **V2** (B < C) → [13,8,9,7] → [12,7,10,7] (B-1, C+1).  
  - **V3** (C > D) → [9,8,10,7] → [9,8,9,7] (C-1).  

**Unresolved Cases:**  
- Rules for **V1** when A == B or A < B, **V2** when B == C or B > C, and **V3** when C == D or C < D are not tested here.  

**Note:** This skill applies to the observed conditions in H15 but does not generalize to untested scenarios.
