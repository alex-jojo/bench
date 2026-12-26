---
name: state-prediction-q06-h05
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Supported Rules:**
- **K2 (B):** When both blue cards are in positions 1–3 (**BOTH_LEFT**), pressing K2 swaps them to positions 2 and 4.  
  *(Observed in H05, step 1: B65 [1], B12 [3] → B65 [2], B12 [4])*.

- **K3 (R):** When red cards are split (one in positions 1–3, one in 4–6), pressing K3 moves them to positions 4 and 6.  
  *(Observed in H05, steps 2 and 4: R81 [3], R29 [5] → R81 [4], R29 [6])*.

- **K1 (G):** When green cards are split (e.g., positions 1 and 6), pressing K1 has **no observable effect**.  
  *(Observed in H05, step 3: G95 [1], G88 [6] → unchanged after K1 press)*.

**Applicability:**  
- Use K2 to resolve **BOTH_LEFT** blue cards.  
- Use K3 to resolve **SPLIT** red cards by moving them to the right half.  
- Avoid using K1 for split green cards (no effect observed).  

**Unresolved Cases:**  
- Effects of K2 when blue cards are **BOTH_RIGHT** or **SPLIT**.  
- Effects of K1 when green cards are **BOTH_LEFT** or **BOTH_RIGHT**.  
- Effects of K3 when red cards are **BOTH_LEFT** or **BOTH_RIGHT**.  

**Evidence Sources:**  
- H05 steps 1–5 (K2, K3, K1 actions and their outcomes).  
- Terminal reward 0 indicates goal not reached within budget.
