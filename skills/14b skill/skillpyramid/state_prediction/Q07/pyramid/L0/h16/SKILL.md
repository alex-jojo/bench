---
name: state-prediction-q07-h16
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When the two B cards are *SPLIT* (one in positions 1–3, one in 4–6), the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
  - Observed in **H16** steps 1 and 4.  
- **K2 (R)**:  
  - **BOTH_LEFT** (both R cards in positions 1–3): Rule `[5, 2, 3, 4, 1, 6]` (observed in H16 step 2).  
  - **SPLIT** (R cards in positions 1–3 and 4–6): Rule `[5, 1, 2, 3, 4, 6]` (observed in H16 step 3).  

**Unresolved Cases:**  
- No evidence for **K1** with **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2** with **BOTH_RIGHT**.  

**Observations:**  
- The trajectory confirms the rules for K1 (SPLIT) and K2 (BOTH_LEFT/SPLIT).  
- Failed to reach the goal within the budget, but individual steps align with the derived rules.  

**Action Plan:**  
Use the above rules for K1 and K2 in future tasks. Test unobserved branches (e.g., K1 with BOTH_LEFT) to refine the skill.
