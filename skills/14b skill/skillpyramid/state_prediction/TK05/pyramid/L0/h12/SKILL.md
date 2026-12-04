---
name: state-prediction-tk05-h12
description: |
  **Skill: Valve Effects Based on Tank Comparisons**
---

```markdown
**Skill: Valve Effects Based on Tank Comparisons**

**Observed Rules:**
- **V1 (A-B):**  
  - *EQUAL*: A decreases by 1 (observed in H12 step 1).  
  - *LOW (A < B)*: A decreases by 1, C increases by 1 (observed in H12 steps 3 and 5).  
- **V2 (B-C):**  
  - *HIGH (B > C)*: C increases by 1 (observed in H12 step 2).  
- **V3 (C-D):**  
  - *LOW (C < D)*: B, C, D each increase by 1 (observed in H12 step 4).  

**Unresolved Cases:**  
- V1's effect when A > B (HIGH) is untested.  
- V2's effects when B = C or B < C are untested.  
- V3's effects when C = D or C > D are untested.  

**Applicability:**  
These rules apply to the observed comparisons in H12. Untested scenarios remain possible but are not ruled out by this trajectory.
```
