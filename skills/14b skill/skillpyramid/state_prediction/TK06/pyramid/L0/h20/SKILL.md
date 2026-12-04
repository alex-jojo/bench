---
name: state-prediction-tk06-h20
description: |
  **Skill:**
---

**Skill:**  
When **V1** is opened and **A > B (HIGH)**, the change is **[A+1, B+0, C-1, D+1]**. When **V2** is opened and **B > C (HIGH)**, the change is **[A+0, B+0, C+1, D-1]**. When **V3** is opened and **C < D (LOW)**, the change is **[A+0, B+1, C+0, D-1]**. These patterns are confirmed by **trajectory H20** (steps 1, 5, 6, 8).  

**Unresolved Cases:**  
- **V1** (EQUAL/LOW), **V2** (EQUAL/LOW), and **V3** (HIGH/EQUAL) remain untested. No evidence rules them out.  

**Applicability:**  
The observed rules apply strictly to the tested comparison states. Alternative explanations for untested cases are preserved.  

**Citations:**  
- Trajectory H20: Steps 1 (V1-HIGH), 5 (V1-HIGH), 6 (V2-HIGH), 8 (V3-LOW).
