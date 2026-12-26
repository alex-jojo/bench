---
name: state-prediction-q09-h09
description: |
  Skill for Instance Q09
---

### Skill for Instance Q09

**Supported Rules:**
- **K1 (Red):** When both red cards are in the **right half** (positions 4–6), apply the permutation `[2, 3, 4, 5, 6, 1]` (rotating the first element to the end).  
- **K2 (Blue):**  
  - If both blue cards are in the **left half** (positions 1–3), apply `[1, 3, 4, 5, 6, 2]` (moving the second blue card to the end).  
  - If blue cards are **split** (one in left, one in right), apply `[5, 2, 3, 4, 1, 6]` (moving the left blue card to position 5).  
- **K3 (Green):**  
  - If both green cards are in the **left half** (positions 1–3), apply `[5, 1, 2, 3, 4, 6]` (moving the first green card to position 2).  
  - If green cards are **split** (one in left, one in right), [reuse skill: k3-green-split-rearrangement | when: K3 (Green) and split cards | provides: move left green to 4, right to 6].  

**Applicability:**  
These rules are confirmed by trajectory **H09**, which applies the above permutations for each key and branch. For example, pressing **K2** on split blue cards (step 3) uses `[5, 2, 3, 4, 1, 6]`, and **K3** on split green cards (step 5) uses [reuse skill: k3-green-split-rearrangement | when: K3 (Green) and split cards | provides: move left green to 4, right to 6].  

**Unresolved Cases:**  
- **K1** has no observed behavior for **BOTH_LEFT** or **SPLIT** green/red cases.  
- **K2** and **K3** may have other untested scenarios (e.g., K2 on BOTH_RIGHT, K3 on BOTH_RIGHT).  

**Note:** The trajectory failed to reach the goal, but the rules are valid based on the evidence. Future attempts should apply these rules while exploring untested branches.  

Cite: Trajectory H09 (steps 1–5).
