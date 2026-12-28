---
name: state-prediction-tk05-h02
description: |
  Skill: Valve Delta Inference from Trajectory
---

```markdown
### Skill: Valve Delta Inference from Trajectory

**Supported Rules:**
- **V2 (B/C):**  
  - **EQUAL:** [0, +1, 0, 0] (e.g., step 2: B=3, C=3 → C increases by 1).  
  - **LOW:** [0, 0, +1, 0] (e.g., step 4: B=3, C=4 → C increases by 1).  
- **V3 (C/D):**  
  - **LOW:** [0, 0, +1, +1] (e.g., step 1: C=2, D=4 → C/D increase by 1).  
  - **HIGH:** [0, 0, 0, -1] (e.g., step 6: C=6, D=5 → D decreases by 1).  

**Unresolved Cases:**  
- **V2 (HIGH):** No observed steps where B > C.  
- **V3 (EQUAL):** No observed steps where C = D.  
- **V1 (A/B):** No steps where V1 is opened.  

**Evidence from Trajectory H02:**  
- Step 1 (V3, LOW): [6,4,2,4] → [6,3,3,5] (C/D +1).  
- Step 2 (V2, EQUAL): [6,4,2,4] → [5,3,4,4] (C +1).  
- Step 6 (V3, HIGH): [7,3,6,5] → [7,2,6,4] (D -1).  

**Unverified Possibilities:**  
- V2 in HIGH: Could involve B > C, e.g., B=5, C=4 → delta [?, ?, +1, ?].  
- V3 in EQUAL: If C=D, e.g., C=3, D=3 → delta [?, ?, ?, ?].  
- V1: No data, so no rules inferred.  

**Conclusion:**  
Rules for V2 (EQUAL/LOW) and V3 (LOW/HIGH) are confirmed. Remaining cases require further trajectory data.
```
