---
name: state-prediction-tk04-h12
description: |
  Skill: Valve Action Effects from Trajectory H12
---

```markdown
# Skill: Valve Action Effects from Trajectory H12

## Supported Rules
- **V1 (A-B comparison):**
  - **EQUAL (A=B):** Decreases A by 1, increases C by 1.  
    *(Observed in H12 step 1: [7,7,10,10] → [6,7,11,10])*  
  - **LOW (A < B):** Increases B by 1.  
    *(Observed in H12 steps 2 and 5: [6,7,11,10] → [6,8,11,10] and [6,7,11,12] → [6,8,11,12])*  

- **V3 (C-D comparison):**
  - **HIGH (C > D):** Decreases B by 1, increases D by 1.  
    *(Observed in H12 step 3: [6,8,11,10] → [6,7,11,11])*  
  - **EQUAL (C=D):** Increases D by 1.  
    *(Observed in H12 step 4: [6,7,11,11] → [6,7,11,12])*  

## Unresolved Cases
- **V1 (HIGH case, A > B):** No observed data in H12.  
- **V2 (B-C comparison):** No actions on V2 in H12.  
- **V3 (LOW case, C < D):** No observed data in H12.  

## Notes
- Rules apply only to the specific comparison cases and valves tested in H12.  
- Other possibilities (e.g., V1 HIGH, V2 cases, V3 LOW) remain untested and require further evidence.
```
