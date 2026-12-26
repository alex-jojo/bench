---
name: state-prediction-q10-h06
description: |
  Skill for Instance Q10
---

```markdown
### Skill for Instance Q10

**Supported Rules:**
- **K3 (R):** When both red cards are in the right half (positions 4-6), **swap positions 2 and 6**.  
  - Observed in step 1: R70 (pos 6) → pos 2; G38 (pos 2) → pos 6.  
- **K1 (G):** When both green cards are in the right half (positions 4-6), **move the green in position 4 to 6 and the green in position 6 to 5**.  
  - Observed in step 3: G48 (pos 4) → pos 6; G38 (pos 6) → pos 5.  

**Unresolved Cases:**
- **K3 (R):** No evidence for `BOTH_LEFT` or `SPLIT` branches in this trajectory.  
- **K2 (B):** No presses of K2 in this trajectory; rules are untested.  

**Trajectory Evidence:**  
- H06: Steps 1 (K3, BOTH_RIGHT), 3 (K1, BOTH_RIGHT).  
- No terminal reward achieved; budget exhausted without reaching the goal.  
```
