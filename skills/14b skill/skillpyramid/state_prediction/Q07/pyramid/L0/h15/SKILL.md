---
name: state-prediction-q07-h15
description: |
  **Skill for Instance Q07**
---

**Skill for Instance Q07**  
For each key press, apply the following rules based on the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) determined by the positions of the inspected color's two cards:  

- **K1 (B)**:  
  - **BOTH_LEFT**: Swap positions 1 ↔ 4 and 2 ↔ 3.  
  - **SPLIT**: Swap positions 3 ↔ 6.  
  - *Unobserved*: BOTH_RIGHT (no evidence in this trajectory).  

- **K2 (R)**:  
  - **BOTH_LEFT**: Swap positions 1 ↔ 5.  
  - **BOTH_RIGHT**: Swap positions 5 ↔ 4 and 6 ↔ 5 (left-shift R cards in the right half).  
  - *Unobserved*: SPLIT (no evidence in this trajectory).  

- **K3 (G)**:  
  - **SPLIT**: Swap positions 3 ↔ 6.  
  - **BOTH_LEFT**: Swap positions 2 ↔ 1 and 3 ↔ 2 (left-shift G cards in the left half).  
  - *Unobserved*: BOTH_RIGHT (no evidence in this trajectory).  

**Evidence**:  
- Observed in H15: K2 (BOTH_LEFT → 1↔5), K1 (BOTH_LEFT → 1↔4, 2↔3), K3 (SPLIT → 3↔6), K2 (BOTH_RIGHT → 5↔4, 6↔5), K1 (SPLIT → 3↔6).  
- Unresolved: No data for K3/BOTH_RIGHT or K2/SPLIT.  

**Applicability**: Use these rules to predict the next state for any key press in this instance.
