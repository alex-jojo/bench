---
name: state-prediction-q02-h13
description: |
  **Skill Output:**
---

**Skill Output:**

When pressing **K3 (R)**:  
- If **both R cards are split** (one in first half, one in second), **swap the R card in the second half with the card at the end** (e.g., move R from position 4 to 6 and the card at 6 to 5).  
- If **both R cards are in the first half**, **swap them** (e.g., step 4 for K2, but not applicable for K3).  

When pressing **K2 (G)**:  
- If **both G cards are split** (one in first half, one in second), **swap the G card in the second half with the card at the first half’s position** (e.g., move G from 6 to 3 and the card at 3 to 6).  
- If **both G cards are in the first half**, **swap them** (e.g., step 4 for K2).  

**Unverified Cases:**  
- **K1 (B)**: No steps in the trajectory, so its behavior remains untested.  
- **BOTH_RIGHT** (both cards in second half): No evidence in this trajectory to confirm or rule out its effect.  

**Evidence from Trajectory H13:**  
- **K3 (R)**: Split → end swap (steps 1, 2, 5).  
- **K2 (G)**: Split → first-half swap (step 3), BOTH_LEFT → swap (step 4).  
- **Terminal reward 0**: Goal not reached within budget, but individual steps align with inferred rules.  

**Residual Ambiguity:**  
- The exact mechanics for **BOTH_RIGHT** and **K1** remain undefined.  
- The action for **K3** when cards are split may involve cyclical swaps, but no further steps confirm this.  

**Applicability:**  
- Rules apply to the given instance (Q02) based on observed steps.  
- Unresolved cases (e.g., K1, BOTH_RIGHT) require additional data.
