---
name: state-prediction-tk04-h13
description: |
  Skill: Valve Rule Inference from Trajectory H13
---

### Skill: Valve Rule Inference from Trajectory H13

#### Supported Rules:
1. **Valve V1 (A-B connection):**  
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** `[0, +1, 0, 0]`  
     - *Example:* Step 2 (before: [2,8,8,2] → after: [2,9,8,2]).  
     - *Explanation:* A remains unchanged, B increases by 1, C and D unchanged.  

2. **Valve V2 (B-C connection):**  
   - **Comparison Case: EQUAL (B = C)**  
     - **Delta Vector:** `[0, +1, +1, 0]`  
     - *Example:* Step 1 (before: [2,7,7,2] → after: [2,8,8,2]).  
     - *Explanation:* B and C increase by 1, A and D unchanged.  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[+1, -1, +1, 0]`  
     - *Example:* Step 5 (before: [2,11,8,2] → after: [3,10,9,2]).  
     - *Explanation:* A increases by 1, B decreases by 1, C increases by 1, D unchanged.  

#### Unresolved Cases:
- **Valve V1 (HIGH case: A > B):** No evidence in trajectory.  
- **Valve V2 (LOW case: B < C):** No evidence in trajectory.  
- **Valve V3 (C-D connection):** Not used in trajectory.  

#### Key Observations:
- The delta vector for V2 in HIGH case includes a non-intuitive change to tank A, suggesting the rule applies to all four tanks regardless of valve connections.  
- The trajectory’s failure (reward 0) does not invalidate the inferred rules, as the budget was exhausted before reaching the goal.  

#### Note:
This skill applies only to the rules explicitly validated by the trajectory. Other cases remain untested and require further data.
