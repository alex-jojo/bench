---
name: state-prediction-q03-h05
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**

1. **K1 (Green):**  
   - When **green cards are split** (one in positions 1–3, one in 4–6), **swap positions 1 and 3**.  
   - *Evidence:* Trajectory H05, steps 2 and 4. In both cases, pressing K1 with split green cards resulted in swapping the first and third cards (e.g., `[G22, R76, B43, ...]` → `[B43, R76, G22, ...]`).

2. **K3 (Blue):**  
   - When **blue cards are split**, **move the left blue card to the end** (position 6).  
   - *Evidence:* Trajectory H05, step 3. Blue cards were at positions 1 and 5; after pressing K3, the left blue card (B43) moved to position 6.

3. **K2 (Red):**  
   - When **red cards are both in the left half** (positions 1–3), **swap positions 1 and 2, and 3 and 4**.  
   - *Evidence:* Trajectory H05, step 1. Red cards at positions 1 and 3; after pressing K2, they moved to positions 2 and 4, with adjacent cards also shifting.  
   - *Note:* This rule is **provisional** and requires further testing to confirm consistency.

**Unresolved Cases:**  
- The exact effect of **K2 when red cards are split** or both in the right half is **untested**.  
- The **generalization of K1/K3 rules** to other configurations (e.g., K1 with green in both halves) is **not confirmed** by this trajectory alone.

**Applicability:**  
Use the above rules for the observed configurations, but **validate** them with additional trajectories to avoid overfitting.
