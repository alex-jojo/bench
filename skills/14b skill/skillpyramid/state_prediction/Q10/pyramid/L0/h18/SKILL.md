---
name: state-prediction-q10-h18
description: |
  **Skill for Instance Q10**
---

**Skill for Instance Q10**  
- **K3 (inspects R):** When both R cards are in positions 1–3 (**BOTH_LEFT**), rotate the first three positions left once (e.g., [R18, G74, R39, ...] → [G74, R39, B9, ...]). Observed in **H18 Step 1**.  
- **K2 (inspects B):** When B cards are split (one in 1–3, one in 4–6), move the left B to the end and shift others left. Observed in **H18 Step 2** (B9 at position 3 → position 6).  
- **Unresolved:** K2’s rule for **BOTH_LEFT** (B cards in 1–3) is untested in this trajectory. The action in **H18 Step 3** (B cards at positions 2–3) resulted in B28 moving to position 5, but no clear pattern is confirmed.  
- **Terminal failure:** The trajectory did not reach the goal despite these actions, indicating further exploration is needed.  

**Evidence:** Trajectory H18 Steps 1–4.  
**Unconfirmed:** K2’s behavior when B cards are in **BOTH_LEFT**.
