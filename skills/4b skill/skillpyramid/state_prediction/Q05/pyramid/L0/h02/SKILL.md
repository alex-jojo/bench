---
name: state-prediction-q05-h02
description: |
  Skill: Key Press Rearrangement Rules
---

```markdown
### Skill: Key Press Rearrangement Rules

**Rules:**
- **K1 (Blue):**  
  - **BOTH_RIGHT:** Swap the two Blue cards with the card at position 1 (leftmost) and keep the second Blue card at position 5.  
  - **BOTH_LEFT:** Not tested in this instance.  
  - **SPLIT:** Not tested in this instance.  

- **K2 (Red):**  
  - **BOTH_LEFT:** Move the two Red cards to positions 2 and 3, and swap the card at position 6 (B47) with position 1.  
  - **BOTH_RIGHT:** Not tested in this instance.  
  - **SPLIT:** Not tested in this instance.  

- **K3 (Green):**  
  - **SPLIT:** Move the left Green card to position 3 and keep the right Green card at position 6.  
  - **BOTH_LEFT:** Not tested in this instance.  
  - **BOTH_RIGHT:** Not tested in this instance.  

**Applicability:**
- **K1 (BOTH_RIGHT):** Observed in trajectory H02 step 3, where Blue cards (B47, B8) at positions 4 and 5 were moved to 1 and 5.  
- **K2 (BOTH_LEFT):** Observed in trajectory H02 step 1, where Red cards (R10, R45) at positions 1 and 2 were moved to 2 and 3, with B47 (position 6) moved to 1.  
- **K3 (SPLIT):** Observed in trajectory H02 step 2, where Green cards (G37, G44) at positions 1 and 6 were moved to 3 and 6.  

**Unresolved Cases:**
- **K1 (BOTH_LEFT):** No evidence in this instance.  
- **K2 (BOTH_RIGHT):** No evidence in this instance.  
- **K3 (BOTH_LEFT/BOTH_RIGHT):** No evidence in this instance.  

**Tested Possibility:**  
- **K3 (SPLIT):** Confirmed to move the left Green card to position 3.  

**Unconfirmed Possibility:**  
- **K1 (BOTH_LEFT):** No data to confirm or deny.  
- **K2 (BOTH_RIGHT):** No data to confirm or deny.  
- **K3 (BOTH_LEFT/BOTH_RIGHT):** No data to confirm or deny.  

**Trajectory ID:** H02  
**Observations:**  
- The key press effects are consistent with the rules for K1 (BOTH_RIGHT), K2 (BOTH_LEFT), and K3 (SPLIT) as described.  
- The terminal reward of 1 confirms the goal was reached within the budget.  
```
