---
name: state-prediction-q04-h13
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**
- **K1 (Red):**  
  - **BOTH_RIGHT**: Move the rightmost red to the front (position 1), and the left red stays in position 4.  
  - **SPLIT**: Move the right red (position 4) to position 3.  
  *(Evidence: Trajectory H13, steps 4–5.)*  

- **K2 (Green):**  
  - **BOTH_RIGHT**: Move the rightmost green to the front (position 1), and the left green moves to position 5.  
  *(Evidence: Trajectory H13, step 2.)*  

- **K3 (Blue):**  
  - **BOTH_LEFT**: Move the rightmost blue to the front (position 1), and the left blue moves to position 2.  
  *(Evidence: Trajectory H13, steps 1–3.)*  

**Unresolved Cases:**  
- **K3 (Blue)**: Effects when cards are **SPLIT** (one in left, one in right) are untested.  
- **K2 (Green)**: Effects when cards are **SPLIT** are untested.  

**Applicability:**  
These rules apply to the observed configurations in the successful trajectory H13. They align with the terminal reward of 1, confirming the goal was reached within the budget. Alternative explanations (e.g., different rearrangement rules) are not ruled out by this single trajectory.  

**Caveat:**  
A single example cannot establish universal rules. Further testing is needed to confirm consistency across all configurations.
