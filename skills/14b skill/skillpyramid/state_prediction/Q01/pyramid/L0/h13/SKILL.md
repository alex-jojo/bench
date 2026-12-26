---
name: state-prediction-q01-h13
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**  
  - *BOTH_RIGHT*: Move the first red card (leftmost in the right half) to the end.  
    *(Observed in Step 2: R41 moved from position 4 to 6.)*

- **K2 (Blue):**  
  - *BOTH_LEFT*: Move the second blue card (rightmost in the left half) to the end.  
    *(Observed in Step 3: B16 moved from position 3 to 6.)*  
  - *SPLIT*: Swap the two blue cards.  
    *(Observed in Step 4: B56 and B16 swapped positions.)*

- **K3 (Green):**  
  - *BOTH_LEFT*: Move the first green card (leftmost in the left half) to the end.  
    *(Observed in Step 1: G9 moved from position 1 to 6.)*  
  - *SPLIT*: Move the green card in the right half to the end.  
    *(Observed in Step 5: G9 moved from position 4 to 6.)*

**Unresolved Cases:**  
- K2 when both blue cards are in the right half (*BOTH_RIGHT*).  
- K3 when both green cards are in the right half (*BOTH_RIGHT*).  

**Applicability:**  
Use the above rules for the tested branches. Unresolved cases may require further testing.  

**Evidence:**  
- Trajectory H13 Steps 1–5 confirm the rules for observed branches.  
- The terminal reward (0) indicates the goal was not reached, but intermediate steps align with the derived rules.
