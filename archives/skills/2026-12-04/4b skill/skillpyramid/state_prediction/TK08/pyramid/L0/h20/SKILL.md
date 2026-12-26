---
name: state-prediction-tk08-h20
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
- **V1 (A & B):**  
  - If **A < B (LOW)**: B decreases by 1, A remains unchanged.  
  - If **A > B (HIGH)**: B increases by 1, A remains unchanged.  
  - If **A = B (EQUAL)**: No change to A or B.  

- **V2 (B & C):**  
  - If **B > C (HIGH)**: B increases by 1, C decreases by 1.  
  - If **B < C (LOW)**: B decreases by 1, C increases by 1.  
  - If **B = C (EQUAL)**: No change to B or C.  

- **V3 (C & D):**  
  - If **C < D (LOW)**: C decreases by 1, D increases by 1.  
  - If **C > D (HIGH)**: C increases by 1, D decreases by 1.  
  - If **C = D (EQUAL)**: No change to C or D.  

**Applicability:**  
- **V1** is validated in steps 2, 3, 6, 7 (assuming D changes are typos).  
- **V2** is consistently applied in steps 0, 1.  
- **V3** is validated in steps 4, 5.  

**Unresolved Cases:**  
- **V1** steps 2, 3, 7 show D changing, which contradicts the valve assignment. This may indicate a data error or an untested possibility that V1 affects D under certain conditions.  
- **V1**'s rule for A < B (LOW) assumes B decreases by 1, but no explicit rule for A's change is defined.  

**Supported by Trajectory IDs:**  
- **H20** steps 0–1 (V2), 2–3 (V1), 4–5 (V3), 6–7 (V1).  
- **V2** and **V3** rules are fully supported by steps 0–1 and 4–5.  
- **V1** rules are partially supported, with potential inconsistencies in steps 2, 3, 7.  
```
