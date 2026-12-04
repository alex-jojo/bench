---
name: state-prediction-q11-h14
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Supported Rules:**
- **K1 (R):**  
  - When both red cards are in the **left half** (positions 1–3), pressing K1 swaps the **first card** with the **rightmost red card** (e.g., step 6: red cards at positions 2–3, resulting in B6 and B14 moving to positions 5–6).  
  - When red cards are **split** (one in left, one in right), pressing K1 swaps the **first card** with the **left red card** (e.g., step 2: red cards at positions 1 and 6, resulting in G30 moving to position 1).  

- **K2 (G):**  
  - When both green cards are in the **left half** (positions 1–3), pressing K2 swaps the **first card** with the **rightmost green card** (e.g., step 1: green cards at positions 2–3, resulting in R39 moving to position 1).  

- **K3 (B):**  
  - When both blue cards are in the **right half** (positions 4–6), pressing K3 swaps the **third card** with the **last card** (e.g., step 5: blue cards at positions 4–5, resulting in G10 moving to position 6).  

**Unresolved Cases:**  
- The exact rearrangement rules for K1 when red cards are in the **right half** (step 4) and for K3 when blue cards are **split** (step 3) are not fully determined by this trajectory.  
- No evidence rules out alternative explanations for the observed transitions.  

**Citations:**  
- Trajectory H14: Steps 1 (K2, BOTH_LEFT), 2 (K1, SPLIT), 3 (K3, SPLIT), 4 (K1, BOTH_RIGHT), 5 (K3, BOTH_RIGHT), 6 (K1, BOTH_LEFT).  

This skill captures the observed behavior from the trajectory while acknowledging unresolved edge cases.
