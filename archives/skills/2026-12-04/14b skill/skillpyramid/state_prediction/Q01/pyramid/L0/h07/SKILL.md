---
name: state-prediction-q01-h07
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

#### Supported Rules:
- **K3 (G):**  
  - **BOTH_RIGHT**: Swap positions 4 and 6 (observed in steps 4 and 6).  
  - **SPLIT**: Swap positions 4 and 5 (observed in step 2).  

- **K1 (R):**  
  - **BOTH_LEFT**: Swap positions 1 and 2 (observed in step 5).  
  - **SPLIT**: Move the right R (position 4) to position 1, and the left R (position 1) to position 2 (observed in step 3).  

#### Unresolved Cases:
- **K2 (B):** Only observed in **BOTH_LEFT** (step 1), where the second B (position 3) moved to position 6, and position 4 (G34) moved to position 3. The exact rule (e.g., swapping positions 3 and 4, or a more complex shift) is unclear. No other cases for K2 are tested.  

#### Evidence and Applicability:
- The rules for **K3** and **K1** are supported by direct observations in the trajectory.  
- **K2** remains untested in other cases (e.g., SPLIT or BOTH_RIGHT), so its behavior in those scenarios is unknown.  

#### Trajectory Citations:
- **K3**: Steps 2, 4, 6.  
- **K1**: Steps 3, 5.  
- **K2**: Step 1 (only case).  

This skill applies to future tasks in the same instance, with caution for K2's unresolved behavior.
