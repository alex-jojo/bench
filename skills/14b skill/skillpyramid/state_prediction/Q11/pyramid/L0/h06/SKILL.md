---
name: state-prediction-q11-h06
description: |
  **Skill for Instance Q11:**
---

**Skill for Instance Q11:**

- **K1 (Red) - BOTH_RIGHT:** When both red cards are in positions 4–6 (right half), apply the permutation `[1,5,3,4,2,6]` (e.g., step 1 of H06).  
- **K3 (Blue) - SPLIT:** When blue cards are split (one in left half, one in right half), apply `[1,3,4,5,6,2]` (e.g., steps 2 and 4 of H06).  
- **K2 (Green) - SPLIT:** When green cards are split (e.g., positions 1 and 5), apply `[1,2,3,6,5,4]` (e.g., step 3 of H06).  

**Applicability:**  
- These rules are supported by trajectory H06, where each key-branch combination produced consistent results.  
- **Unresolved cases:** Rules for K1/BOTH_LEFT, K2/BOTH_LEFT/RIGHT, and K3/BOTH_LEFT/RIGHT are untested in this instance.  

**Observations:**  
- The terminal reward confirms the goal was reached via these rules.  
- Intermediate steps (e.g., step 3 of H06) show correct application of K2/SPLIT, even if the green cards were in positions 1 and 5.  

**Limitations:**  
- Single-example rules may not generalize; further testing is needed for other branches.
