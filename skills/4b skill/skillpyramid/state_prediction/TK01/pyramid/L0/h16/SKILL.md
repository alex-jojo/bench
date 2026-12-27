---
name: state-prediction-tk01-h16
description: |
  Skill: Valve Rules from Trajectory H16
---

```markdown
### Skill: Valve Rules from Trajectory H16

**Supported Rules:**
- **V1 (A/B comparison):**  
  - **HIGH (A > B):** Delta [1, 0, 1, 0]  
    (Observed in steps 1 and 3: A↑1, B→, C↑1, D→)
- **V2 (B/C comparison):**  
  - **LOW (B < C):** Delta [0, -1, +1, -1]  
    (Observed in steps 2 and 4: B↓1, C↑1, D↓1, A→)

**Unverified Cases:**
- **V1 EQUAL (A = B):** No data in trajectory.  
- **V2 EQUAL (B = C):** No data in trajectory.  
- **V3 (C/D comparison):** Not used in trajectory.  

**Applicability:**  
Rules apply only to the comparison cases observed in the trajectory. Other cases require further evidence.  
**Unresolved:**  
No rules are ruled out in this instance; all possibilities remain open unless contradicted by new data.
```
