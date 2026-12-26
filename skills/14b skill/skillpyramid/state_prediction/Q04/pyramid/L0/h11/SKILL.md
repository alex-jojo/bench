---
name: state-prediction-q04-h11
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

- **K1 (R):**  
  - **SPLIT** (one red card in positions 1–3, one in 4–6): Swap the first card (position 1) with the right red card (position 6). The left red card remains in its position.  
  - *Observed in H11, step 1: R82 (position 6) moved to 1, B65 (position 1) to 6.*

- **K2 (G):**  
  - **BOTH_LEFT** (both green cards in positions 1–3): Swap positions 2 and 4.  
    - *Observed in H11, step 2: G44 (position 2) moved to 4, R18 (position 4) to 2.*  
  - **SPLIT** (one green in 1–3, one in 4–6): Swap positions 3 and 6, and swap positions 4 and 5.  
    - *Observed in H11, steps 3 and 5: G5 (position 3) ↔ 6, B34 (position 4) ↔ 5.*

- **K3 (B):**  
  - **BOTH_RIGHT** (both blue cards in positions 4–6): Swap positions 2 and 3, and swap positions 4 and 5.  
    - *Observed in H11, step 4: G44 (position 2) ↔ 3, B34 (position 4) ↔ 5.*

**Unresolved Cases:**  
- No evidence for K1/BOTH_LEFT or K1/BOTH_RIGHT.  
- No evidence for K3/SPLIT or K3/BOTH_LEFT.  
- Rules are inferred from H11’s trajectory; further data may refine or contradict these patterns.  

**Cited Trajectory:** H11 (steps 1–5).
