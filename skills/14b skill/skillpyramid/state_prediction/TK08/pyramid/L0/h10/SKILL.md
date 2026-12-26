---
name: state-prediction-tk08-h10
description: |
  **Skill:**
---

**Skill:**  
- **V2 EQUAL (B=C):** Apply `[-1, -1, 0, 0]` (observed in H10 step 1).  
- **V2 LOW (B < C):** Apply `[0, -1, 0, 0]` (observed in H10 step 3).  
- **V3 HIGH (C > D):** Observed deltas `[-1, 0, 0, -1]` (H10 step 2) and `[0, 0, 0, -1]` (H10 step 4). The evidence is inconclusive; further testing required to confirm the exact rule.  

**Observations:**  
- V2's deltas for EQUAL and LOW cases are consistent with the trajectory.  
- V3's HIGH case shows conflicting deltas, suggesting uncertainty in its rule.  
- The trajectory supports V2's rules but leaves V3's HIGH case unresolved.
