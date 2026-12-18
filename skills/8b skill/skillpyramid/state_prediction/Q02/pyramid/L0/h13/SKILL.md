---
name: state-prediction-q02-h13
description: |
  Skill: Rearrangement Rules for Keys K2 and K3
---

### Skill: Rearrangement Rules for Keys K2 and K3

**Supported Rules:**

- **K2 (Color G):**
  - **Case: SPLIT** (one G in first half, one in second half):  
    The right G card (in positions 4-6) is moved to the left half, inserting after the left G card (in positions 1-3).  
    *Example:* In step 3, G98 (position 4) moves to position 3 after G64 (position 2).  
  - **Case: BOTH_LEFT** (both Gs in positions 1-3):  
    The left G card is moved to the end (position 6), and the right G card moves to the left.  
    *Example:* In step 4, G64 (position 2) moves to position 6, and G98 (position 3) moves to position 2.  

- **K3 (Color R):**
  - **Case: SPLIT** (one R in first half, one in second half):  
    The right R card (in positions 4-6) is moved to the end (position 6).  
    *Example:* In step 1, R30 (position 4) moves to position 6.  
  - **Unresolved Case:** When both Rs are in the second half (BOTH_RIGHT), the rule is unclear. Further observations are needed.  

**Unresolved Cases:**
- **K3 (BOTH_RIGHT):** No recorded steps with this case in the trajectory.  
- **K1 (Color B):** No steps involving K1 in this trajectory, so its rules remain untested.  

**Evidence from Trajectory H13:**  
- The terminal reward is 0, indicating the goal state was not achieved within the budget.  
- The observed steps confirm the rules for K2 and K3 in specific cases, but exceptions or alternative explanations may exist.  

**Alternative Explanations:**  
- The rules for K3 in SPLIT cases might involve shifting the right R card leftward if already at the end (e.g., step 2).  
- K1’s behavior could differ in other scenarios, but this trajectory does not provide evidence.  

This skill applies to the instance Q02 and is based on the provided trajectory H13.
