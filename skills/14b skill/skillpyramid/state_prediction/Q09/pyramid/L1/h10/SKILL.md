---
name: state-prediction-q09-h10
description: |
  Skill for Instance Q09 with K3 Green Split Reuse
---

### Skill for Instance Q09

**Supported Rules:**

- **K1 (Red):**
  - **BOTH_RIGHT**: Left-rotate the queue by 1 (positions `[2,3,4,5,6,1]`).  
    *Evidence: Step 1 of H10 (before: [G31,B16,B48,R32,R47,G88] → after: [B16,B48,R32,R47,G88,G31]).*
  - **BOTH_LEFT**: Swap positions 3 and 6.  
    *Evidence: Step 3 of H10 (before: [B16,R47,R32,B48,G88,G31] → after: [B16,R47,G31,B48,G88,R32]).*
  - **SPLIT**: Unobserved; rule unknown.

- **K2 (Blue):**
  - **SPLIT**: Swap positions 1 and 5.  
    *Evidence: Step 4 of H10 (before: [B16,R47,G31,B48,G88,R32] → after: [G88,R47,G31,B48,B16,R32]).*
  - **BOTH_LEFT/BOTH_RIGHT**: Unobserved; rule unknown.

- **K3 (Green):**
  - **BOTH_RIGHT**: Swap positions 2 and 4.  
    *Evidence: Step 2 of H10 (before: [B16,B48,R32,R47,G88,G31] → after: [B16,R47,R32,B48,G88,G31]).*
  - **BOTH_LEFT**: Unobserved; rule unknown.
  - **SPLIT**: [reuse skill: k3-green-split-rearrangement | when: K3 (Green) in SPLIT branch | provides: Rearrange split green cards to positions 4 and 6]

**Unresolved Cases:**  
No evidence exists for K1's SPLIT, K2's BOTH_LEFT/BOTH_RIGHT, or K3's BOTH_LEFT. These remain untested and could vary.  

**Applicability:**  
Use the above rules for their respective branches. If a key's branch is untested, avoid assuming its effect.  

**Trajectory Context:**  
Trajectory H10 confirms the rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (SPLIT), and K3 (BOTH_RIGHT). The terminal reward of 0 indicates the goal was not reached within the budget, but individual steps align with the derived rules.
