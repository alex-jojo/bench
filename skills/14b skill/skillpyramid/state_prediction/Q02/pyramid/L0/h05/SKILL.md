---
name: state-prediction-q02-h05
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Supported Rules:**
1. **K1 (B inspection) - SPLIT (one B in positions 1–3, one in 4–6):**  
   - Rearrange the first three positions as `[position4, position1, position2]`, move the left B to position4, and leave positions5–6 unchanged.  
   - *Evidence:* Step 1 (H05) and Step 4 (H05).

2. **K3 (R inspection) - BOTH_LEFT (both R in positions 1–3):**  
   - Rearrange the first three positions as `[position3, position1, position2]`.  
   - *Evidence:* Step 2 (H05).

3. **K2 (G inspection) - SPLIT (one G in positions 1–3, one in 4–6):**  
   - Swap positions3 and 6.  
   - *Evidence:* Step 3 (H05) and Step 6 (H05).

**Unresolved Cases:**  
- No evidence for K1 with BOTH_LEFT/BOTH_RIGHT, K3 with SPLIT/BOTH_RIGHT, or K2 with BOTH_LEFT/BOTH_RIGHT. These remain untested.  

**Observations from Trajectory H05:**  
- K1 SPLIT actions consistently apply the `[4,1,2]` rule for the first three positions.  
- K3 BOTH_LEFT swaps the first three positions to `[3,1,2]`.  
- K2 SPLIT swaps positions3 and 6.  
- The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps followed the derived rules.  

**Note:** Always verify branch conditions (BOTH_LEFT, SPLIT, BOTH_RIGHT) before applying rules. Unobserved cases should not be assumed.
