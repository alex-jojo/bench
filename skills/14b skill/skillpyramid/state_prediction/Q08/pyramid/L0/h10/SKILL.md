---
name: state-prediction-q08-h10
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**
- **K1 (G):** When both G cards are in positions 1–3 (**BOTH_LEFT**), apply the rearrangement rule: `[1, 2, 4, 5, 6, 3]`.  
  *Example:* Trajectory H10, Step 1: G cards at positions 2–3 → new queue becomes `[B30, G58, B73, R64, R63, G77]`.

- **K2 (R):** When both R cards are in positions 4–6 (**BOTH_RIGHT**), swap positions 3 and 5.  
  *Example:* Trajectory H10, Steps 2 and 4: R cards at positions 4–5 → R63 and R64 are swapped with positions 3 and 5, respectively.

- **K3 (B):** When B cards are split (one in 1–3, one in 4–6, **SPLIT**), move the last card (position 6) to the front and shift others forward.  
  *Example:* Trajectory H10, Step 3: B cards at positions 1 and 5 → new queue becomes `[G77, B30, G58, R63, R64, B73]`.

**Applicability:**  
These rules are derived from the trajectory H10, where the same key and branch (e.g., K2 with BOTH_RIGHT) consistently applied the same rearrangement. The terminal reward confirms the goal was reached using these steps.

**Unresolved Cases:**  
- No evidence for K1/SPLIT or K3/BOTH_LEFT/BOTH_RIGHT.  
- No alternative rules are ruled out for K3/SPLIT due to limited data (only one observed case).  

**Cited Trajectory:** H10 (Steps 1–4).
