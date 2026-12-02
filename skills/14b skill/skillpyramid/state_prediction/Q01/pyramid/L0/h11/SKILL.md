---
name: state-prediction-q01-h11
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Observed Rules:**
- **K1 (R):**  
  - If both red cards are in the **left half** (positions 1–3), pressing K1 **swaps them**.  
  - If red cards are **split** (one in left, one in right), pressing K1 **swaps their positions** (e.g., in trajectory H11, R43 [pos 2] and R47 [pos 5] moved to pos 3 and 1, respectively).  

- **K2 (B):**  
  - If both blue cards are **split** (one in left, one in right), pressing K2 **swaps them** (e.g., in H11, B90 [pos 3] and B3 [pos 6] swapped to pos 6 and 3).  

**Unresolved Cases:**  
- **K3 (G):** Only one press observed (H11, step 4). When green cards were split (G42 [pos 2], G65 [pos 5]), pressing K3 moved G65 to position 6. This effect is **untested** and may not generalize.  

**Applicability:**  
- The above rules apply to the observed configurations in H11. Other scenarios (e.g., K3 with both green cards in the same half) remain **untested**.  

**Citations:**  
- H11 steps 1 (K2), 2–3 (K1), 4 (K3).
