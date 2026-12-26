---
name: state-prediction-q07-h07
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K1 (B) SPLIT**: When both blue cards are split (one in positions 1-3, one in 4-6), swap positions 3 and 4.  
  - *Evidence*: Trajectory H07 Step 1: Blue cards at positions 1 and 4 → after pressing K1, positions 3 and 4 swapped (R62 ↔ B13).

- **K2 (R) SPLIT**: When both red cards are split (one in 1-3, one in 4-6), rotate the first five positions left by one.  
  - *Evidence*: Trajectory H07 Steps 2–3: Red cards at positions 2 and 6 → after pressing K2, positions 1–5 rotated left (e.g., G56 moved to position 1).

- **K2 (R) BOTH_RIGHT**: When both red cards are in positions 4–6, swap positions 5 and 6.  
  - *Evidence*: Trajectory H07 Step 4: Red cards at positions 4 and 6 → after pressing K2, positions 5 and 6 swapped (B13 ↔ R62).

**Unresolved Cases:**
- **K1 (B) BOTH_LEFT** and **K1 (B) BOTH_RIGHT**: Not tested in this trajectory.  
- **K3 (G)**: No actions involving K3 are recorded here.  

**Applicability:**  
- These rules apply to the observed branches for K1 and K2. Other branches (e.g., K1 BOTH_LEFT) or keys (K3) require further testing.  

**Citations:**  
- Trajectory H07 Steps 1–4 confirm the rules for K1 (SPLIT) and K2 (SPLIT, BOTH_RIGHT).
