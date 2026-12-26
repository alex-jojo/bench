---
name: state-prediction-tk12-h19
description: |
  **Skill:**
---

**Skill:**  
- **V1 (A-B):** If A < B (LOW), apply [-1, 0, +1, 0].  
- **V2 (B-C):** If B < C (LOW), apply [0, 0, +1, -1].  
- **V3 (C-D):** If C > D (HIGH), apply [0, +1, -1, 0].  

**Observations from H19:**  
- These rules are confirmed by the trajectory's steps (e.g., V1 LOW, V2 LOW, V3 HIGH).  
- All changes align with the observed before/after states.  

**Unresolved Cases:**  
- Other comparison outcomes (e.g., V1 HIGH/EQUAL, V2 HIGH/EQUAL, V3 LOW/EQUAL) are untested and remain possible.  
- No evidence rules out alternative effects for these unobserved cases.  

**Applicability:**  
- Apply the above rules when the specified comparison matches the observed condition.  
- Avoid assuming effects for untested scenarios.
