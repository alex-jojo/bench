---
name: state-prediction-q12-h17
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Key Rules Observed:**

1. **K2 (G):**  
   - **Split Case (G cards in positions 1 and 6 or 2 and 6):**  
     Swap the third and sixth positions.  
     *(Observed in steps 2 and 4 of trajectory H17.)*  
   - **BOTH_LEFT Case (G cards in positions 1 and 3):**  
     Swap the first and second positions, and move the first card to the end.  
     *(Observed in step 3 of H17, where [G8, B87, G5, ...] → [B87, G5, R68, ..., G8].)*  

2. **K3 (R):**  
   - **BOTH_RIGHT Case (R cards in positions 5 and 6):**  
     Move the second R (position 6) to the front and the first card to the end.  
     *(Observed in step 5 of H17, where [B87, ..., R56, R68] → [R68, ..., R56, B87].)*  

**Unresolved Cases:**  
- **K1 (B):** Only one split case (positions 1 and 4) was tested. The effect (swapping G8 with B87) is consistent but not generalized.  
- **K2 (G):** The rule for BOTH_LEFT (positions 1 and 3) may not apply to other split configurations (e.g., positions 3 and 6).  
- **K3 (R):** No cases where R cards are split or BOTH_LEFT were tested.  

**Applicability:**  
This skill applies to the observed configurations in H17. Other scenarios (e.g., K1 with different splits, K3 with non-right-aligned R cards) remain untested and require further evidence.  

**Trajectory Evidence:**  
- H17 steps 2–6 confirm K2 and K3 rules for specific split/BOTH cases.  
- H17 step 1 provides partial insight into K1's behavior but lacks sufficient data for generalization.  

**Note:** Always verify split/BOTH status before applying rules, as the same key can yield different effects based on card positions.
