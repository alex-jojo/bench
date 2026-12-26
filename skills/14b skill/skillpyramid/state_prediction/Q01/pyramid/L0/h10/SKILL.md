---
name: state-prediction-q01-h10
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**
  - **BOTH_LEFT:** Swap the two red cards (positions 1–3).  
    *Evidence:* Step 5 (trajectory H10) swaps R49 and R20 when both are in positions 2–3.
  - **SPLIT:** Move the right red card to the front (position 1), and the left red card to position 2.  
    *Evidence:* Step 2 (trajectory H10) moves R49 (position 4) to front and R20 (position 1) to position 2.

- **K2 (Blue):**
  - **SPLIT:** Swap the two blue cards (one in positions 1–3, one in 4–6).  
    *Evidence:* Step 1 (trajectory H10) swaps B75 (position 3) and B32 (position 6).
  - **BOTH_RIGHT:** Move the leftmost blue card (positions 4–6) to the front (position 1).  
    *Evidence:* Step 3 (trajectory H10) moves B32 (position 4) to front.

- **K3 (Green):**
  - **BOTH_RIGHT:** Swap the two green cards (positions 4–6).  
    *Evidence:* Steps 4 and 6 (trajectory H10) swap G23 and G75 when both are in positions 4–5.

**Unresolved Cases:**
- **K3 (Green):** No evidence for **SPLIT** (one green in 1–3, one in 4–6).  
- **K1 (Red):** No evidence for **BOTH_RIGHT** (both red cards in positions 4–6).  
- **K2 (Blue):** No evidence for **BOTH_LEFT** (both blue cards in positions 1–3).

**Applicability:**
- Use the above rules for observed branches. For untested branches, avoid assumptions.  
**Trajectory:** H10 (steps 1–6).
