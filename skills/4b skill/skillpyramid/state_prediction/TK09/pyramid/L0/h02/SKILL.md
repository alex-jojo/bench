---
name: state-prediction-tk09-h02
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Rules Established:**
- **V1 (A & B):**  
  - When **A > B (HIGH)**:  
    - A: 0  
    - B: -1  
    - C: +1  
    - D: +1  
  - **Other comparisons (EQUAL/LOW):** Not observed in this trajectory.

- **V2 (B & C):**  
  - When **B < C (LOW)**:  
    - B: 0  
    - C: 0  
    - D: +1  
  - **Other comparisons (EQUAL/HIGH):** Not observed in this trajectory.

- **V3 (C & D):**  
  - When **C = D (EQUAL)**:  
    - A: -1  
    - B: -1  
    - C: +1  
    - D: 0  
  - When **C > D (HIGH)**:  
    - C: +1  
    - D: 0  
  - **When C < D (LOW):** Not observed in this trajectory.

**Unresolved Cases:**
- **V1** effects for **EQUAL** or **LOW** comparisons (no data).  
- **V2** effects for **EQUAL** or **HIGH** comparisons (no data).  
- **V3** effects for **LOW** comparisons (no data).  

**Evidence-Based Inferences:**
- V3's effect for **HIGH** comparisons is inconsistent in the trajectory (step 2: C+1, step 5: D+1), suggesting possible data anomalies or unaccounted rules.  
- V2's effect for **LOW** comparisons is confirmed, but other cases remain untested.  
- V1's effect for **HIGH** comparisons is consistent across steps.  

**Note:** This skill is based on the observed trajectory and does not generalize beyond the provided data. Untested scenarios may require additional evidence.
```
