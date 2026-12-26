---
name: state-prediction-q08-h14
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**

- **K1 (G):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, apply the order `[5,1,2,3,4,6]` (e.g., steps 3, 5, 7 in H14).
  - **SPLIT**: When one green card is in positions 1–3 and the other in 4–6, apply `[4,2,3,1,5,6]` (e.g., steps 4, 6 in H14).

- **K2 (R):**
  - **BOTH_LEFT**: When both red cards are in positions 1–3, apply `[4,1,2,3,5,6]` (step 2 in H14).

- **K3 (B):**
  - **BOTH_RIGHT**: When both blue cards are in positions 4–6, apply `[3,1,2,4,5,6]` (step 1 in H14).

**Applicability:**  
These rules apply only to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key. For example, K1’s rule for **BOTH_LEFT** (green cards in positions 1–3) and K2’s rules for **SPLIT** or **BOTH_RIGHT** (red cards split or in the right half) are **untested** in this trajectory.

**Unresolved Cases:**  
- No evidence exists for K1 when green cards are in the left half (BOTH_LEFT).  
- No evidence for K2 when red cards are split or in the right half.  
- No evidence for K3 when blue cards are split or in the left half.  

**Observations from H14:**  
- K1’s BOTH_RIGHT and SPLIT rules are confirmed by steps 3, 5, 7 (BOTH_RIGHT) and steps 4, 6 (SPLIT).  
- K2’s BOTH_LEFT rule is confirmed by step 2.  
- K3’s BOTH_RIGHT rule is confirmed by step 1.  

**Note:** A single trajectory cannot establish universal rules for all branches. These are provisional based on H14’s observations.
