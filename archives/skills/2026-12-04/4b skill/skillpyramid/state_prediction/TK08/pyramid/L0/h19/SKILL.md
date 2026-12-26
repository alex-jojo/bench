---
name: state-prediction-tk08-h19
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory evidence establishes the following rules for valve operations:  

- **V1 (A, B):** When **A < B** (LOW), **A remains unchanged** and **B decreases by 1**.  
- **V2 (B, C):** When **B > C** (HIGH), **B increases by 1** and **C remains unchanged**.  
- **V3 (C, D):** When **C < D** (LOW), **C decreases by 1** and **D increases by 1**.  

**Unresolved Cases:**  
- **V1** rules for **A > B** (HIGH) or **A = B** (EQUAL) are untested.  
- **V2** rules for **B < C** (LOW) or **B = C** (EQUAL) are untested.  
- **V3** rules for **C > D** (HIGH) or **C = D** (EQUAL) are untested.  

**Evidence-Based Applicability:**  
The observed steps confirm the above rules for the tested comparisons. For example, V3’s effect on C and D is consistently -1/+1 when C < D. However, untested cases (e.g., B < C or C > D) cannot be inferred from the given trajectory.  

**Trajectory ID:** H19  
**Supported Rules:** V1 (LOW → A unchanged, B -1), V2 (HIGH → B +1, C 0), V3 (LOW → C -1, D +1).  
**Unconfirmed Scenarios:** All other comparison cases for valves.
