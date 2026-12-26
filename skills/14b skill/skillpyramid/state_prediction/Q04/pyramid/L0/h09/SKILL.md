---
name: state-prediction-q04-h09
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K1 (Red)**: When the two red cards are **SPLIT** (one in positions 1–3, one in 4–6), the queue rearranges by rotating positions 3–6 to [4, 5, 6, 3].  
  *Evidence*: Trajectory H09, steps 1 and 4.  
- **K2 (Green)**: When the two green cards are **SPLIT**, the queue rearranges by rotating positions 3–6 to [4, 5, 6, 3].  
  *Evidence*: Trajectory H09, step 3.  
- **K3 (Blue)**: When the two blue cards are **BOTH_LEFT** (both in positions 1–3), the first three positions rotate to [3, 1, 2].  
  *Evidence*: Trajectory H09, step 2.  

**Applicability:**  
- These rules apply **only** to the observed branches (SPLIT for K1/K2, BOTH_LEFT for K3).  
- Other branches (e.g., K1/BOTH_LEFT, K3/SPLIT) are **untested** and not ruled out.  

**Unresolved Cases:**  
- No evidence exists for K1/K2 when their target colors are BOTH_LEFT or BOTH_RIGHT.  
- No evidence exists for K3 when its target color is SPLIT or BOTH_RIGHT.  

**Conclusion:** Use the above rules for the tested branches; avoid assuming behavior for untested cases.
