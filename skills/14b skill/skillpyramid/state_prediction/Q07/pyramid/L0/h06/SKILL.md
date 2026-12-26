---
name: state-prediction-q07-h06
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

- **K3 (G) - SPLIT:** When both G cards are in different halves, they are swapped between the first and second half.  
  *Evidence:* Trajectory H06, Step 1: G22 (pos 3) and G77 (pos 6) swapped to positions 6 and 3, respectively.

- **K1 (B) - SPLIT:** When both B cards are split, positions 3 and 4 are swapped, and positions 5 and 6 are swapped.  
  *Evidence:* Trajectory H06, Step 2: B57 (pos 4) moved to pos 3, and G77 (pos 3) moved to pos 6; R30 (pos 5) moved to pos 4, and G22 (pos 6) moved to pos 5.

**Unresolved Cases:**

- **K2 (R) - SPLIT:** The observed behavior (Trajectory H06, Steps 3–4) suggests that pressing K2 when R cards are split may involve shifting R cards between positions (e.g., R77 from pos 2 → 3, R30 from pos 5 → 1). However, the exact rearrangement rule is **not confirmed** due to limited data. Further steps are needed to validate this pattern.

**Applicability:**  
Use the confirmed rules for K1 and K3 when their respective colors are split. For K2, apply the observed behavior cautiously, noting that it may require additional testing. Unresolved cases (e.g., K2 with SPLIT) should be prioritized for further exploration.
