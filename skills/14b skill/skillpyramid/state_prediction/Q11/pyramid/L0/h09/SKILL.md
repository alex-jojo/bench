---
name: state-prediction-q11-h09
description: |
  Skill for Instance Q11
---

```markdown
### Skill for Instance Q11

**Supported Rules:**

- **K1 (R):**  
  - **BOTH_LEFT:** Swap positions 5 and 6.  
    *Observed in step 6 (before: ["G79","R22","R66","B37","B8","G2"] → after: ["G79","R22","R66","B8","G2","B37"]).*  
  - **SPLIT:** Swap position 1 with position 3.  
    *Observed in step 5 (before: ["R22","G2","G79","B37","B8","R66"] → after: ["G79","R22","G2","B37","B8","R66"]).*

- **K2 (G):**  
  - **BOTH_LEFT:** Move last card (position 6) to front; shift Gs right by 1.  
    *Observed in step 4 (before: ["G2","G79","B37","B8","R66","R22"] → after: ["R22","G2","G79","B37","B8","R66"]).*  
  - **SPLIT:** Move first card (position 1) to end; move left G (position 4) to 3, right G (position 6) to 5.  
    *Observed in step 1 (before: ["R66","B8","R22","G79","B37","G2"] → after: ["B8","R22","G79","B37","G2","R66"]).*

- **K3 (B):**  
  - **BOTH_LEFT:** Swap positions 1 and 4.  
    *Observed in step 3 (before: ["B8","G79","B37","G2","R66","R22"] → after: ["G2","G79","B37","B8","R66","R22"]).*  
  - **SPLIT:** Swap positions 2 and 6; move right B (position 4) to 3.  
    *Observed in step 2 (before: ["B8","R22","G79","B37","G2","R66"] → after: ["B8","G79","B37","G2","R66","R22"]).*

**Unresolved Cases:**  
No untested possibilities in this trajectory. All branches (BOTH_LEFT/SPLIT) for each key are confirmed by multiple steps in H09.  
```
