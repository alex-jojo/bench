---
name: state-prediction-q04-h03
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3 with delegated split-case logic
---

### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Key K2 (G)**  
- **Case: SPLIT (one G in first half, one in second half)**  
  ```text
  [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for G | provides: left-half repositioning]
  ```  
  - **Applicability**: This rule applies when the two G cards are split (one in positions 1–3, one in 4–6).  

#### **Key K1 (R)**  
- **Case: BOTH_LEFT (both R cards in positions 1–3)**  
  **Rule**: **No change** to the queue.  
  - **Example**: In step 1, pressing K1 leaves the R cards (R27, R67) in positions 1 and 3 unchanged.  
  - **Applicability**: This rule applies when both R cards are in the first half.  

#### **Key K3 (B)**  
- **No evidence observed**.  
  - **Unresolved**: No steps involving K3 are recorded in the trajectory.  

#### **Unresolved Cases**  
- **K1 in OTHER cases (BOTH_RIGHT or SPLIT)**: No data to infer rules.  
- **K2 in BOTH_LEFT or BOTH_RIGHT**: No data to infer rules.  

#### **Observations**  
- The trajectory shows that **K2's SPLIT rule** consistently moves the second G card left.  
- **K1's rule** for BOTH_LEFT appears to have **no effect**, but this may be coincidental.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps provide partial evidence for K2's behavior.  

#### **Caveats**  
- A single example (e.g., K1's first step) cannot confirm a rule.  
- The skill assumes K2's SPLIT rule applies universally, but further testing is needed for other cases.  

**Trajectory ID**: H03  
**Evidence**: Steps 2–4 for K2, step 1 for K1.
