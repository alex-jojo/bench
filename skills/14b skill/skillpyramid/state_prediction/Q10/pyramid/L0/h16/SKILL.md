---
name: state-prediction-q10-h16
description: |
  Skill for Instance Q10
---

### Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - *SPLIT* (one G in positions 1–3, one in 4–6): Move the **left G** to position 1, shifting other cards in the first three positions to the right.  
  - *Evidence:* Trajectory H16, Step 1: G61 (pos 3) moved to pos 1; others shifted right.

- **K2 (B):**  
  - *BOTH_LEFT* (both B in positions 1–3): Move the **second B** (not in pos 1) to position 5.  
  - *SPLIT* (one B in 1–3, one in 4–6): Move the **right B** (in 4–6) to position 5.  
  - *Evidence:* Trajectory H16, Steps 2 and 6: B52 (pos 3 → 5) and B64 (pos 6 → 5).

- **K3 (R):**  
  - *SPLIT* (one R in 1–3, one in 4–6): Shift both R cards **right by one position**.  
  - *Evidence:* Trajectory H16, Steps 2 and 4: R77 (pos 3 → 4), R60 (pos 4 → 5).  
  - *BOTH_RIGHT* (both R in 4–6): No change to R positions, but other cards may be rearranged (untested).  

**Unresolved Cases:**  
- K3’s effect on *BOTH_RIGHT* (R cards in 4–6) is unclear. Trajectory H16, Step 5 shows R cards unchanged, but other cards (G87, B64) swapped. Further data needed to confirm if this is a rule or an anomaly.  
- K1’s behavior for *BOTH_LEFT* or *BOTH_RIGHT* is untested in this trajectory.  

**Applicability:**  
Use the above rules for K1, K2, and K3 in their respective branches. Avoid assuming K3’s *BOTH_RIGHT* rule until more evidence is available.
