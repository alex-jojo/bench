---
name: state-prediction-tk06-h09
description: |
  Skill: Valve Action Rules from Trajectory H09
---

```markdown
### Skill: Valve Action Rules from Trajectory H09

**Supported Rules:**
- **V2 (B vs C) when HIGH (B > C):**  
  Increases C by +1, decreases D by -1.  
  *(Observed in steps 1, 2, 5 of H09.)*

- **V3 (C vs D) when LOW (C < D):**  
  Increases B by +1, decreases D by -1.  
  *(Observed in steps 3, 4 of H09.)*

- **V3 (C vs D) when HIGH (C > D):**  
  Increases B by +1, decreases C by -1, increases D by +1.  
  *(Observed in step 6 of H09.)*

- **V1 (A vs B) when LOW (A < B):**  
  Decreases A by -1.  
  *(Observed in step 8 of H09.)*

**Unresolved Cases:**  
- EQUAL comparisons for all valves (V1, V2, V3) are untested.  
- Other scenarios (e.g., V1 when A = B or A > B) are not confirmed.  

**Applicability:**  
The rules apply to the specific comparison states observed in H09. Other cases require further testing.
```
