---
name: state-prediction-q10-h11
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**

- **K1 (G):** When both G cards are split (one in positions 1–3, one in 4–6), swap the left G card with position 3.  
  - *Evidence:* Step 1: G88 (pos 1) and G7 (pos 4) → swapped G88 with pos 3 (B40 → G88).  

- **K3 (R):** When both R cards are in the right half (positions 4–6), swap positions 2 and 6.  
  - *Evidence:* Step 2: R40 (pos 5) and R41 (pos 6) → swapped pos 2 (B47) with pos 6 (R41).  

- **K2 (B):** When both B cards are split (one in positions 1–3, one in 4–6), swap positions 2 and 3, and positions 5 and 6.  
  - *Evidence:* Step 3: B40 (pos 1) and B47 (pos 6) → swapped pos 2 (R41) with pos 3 (G88), and pos 5 (R40) with pos 6 (B47).  

**Unresolved Cases:**  
- Step 4 (K2 with split B cards at positions 1 and 5) did not follow the observed rule for K2 (no swap of positions 5 and 6). This may indicate an untested possibility or an error in the trajectory analysis.  

**Applicability:**  
- These rules apply to the cases observed in trajectory H11. Further testing is needed to confirm consistency across all split and grouped configurations.  

**Trajectory Cited:**  
- H11: Steps 1–4 demonstrate the above effects.
