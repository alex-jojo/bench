---
name: state-prediction-q06-h20
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**
- **K1 (G):**  
  When both G cards are in the **right half** (positions 4–6), swap **positions 1 and 3**.  
  *Evidence:* Trajectory H20, step 3 (before: G68 in 4, G87 in 6 → after: G68 in 4, G87 in 6; positions 1 and 3 swapped).

- **K2 (B):**  
  - **BOTH_RIGHT** (B cards in positions 4–6): Swap **positions 2 and 6**.  
    *Evidence:* Trajectory H20, step 1 (B cards in 5–6 → after: B38 moved to 2, G87 to 6).  
  - **BOTH_LEFT** (B cards in positions 1–3): Swap **positions 1 and 4**.  
    *Evidence:* Trajectory H20, step 4 (B cards in 2–3 → after: R20 in 1, G68 in 4).

- **K3 (R):**  
  When both R cards are in the **left half** (positions 1–3): Swap **positions 1 and 5**.  
  *Evidence:* Trajectory H20, step 2 (R cards in 1–3 → after: R9 in 5, B98 in 1).

**Unresolved Cases:**  
- No observed behavior for **SPLIT** (one card in each half) for any key.  
- No evidence for **K1** or **K3** when their inspected color is in the **left half** (for K1) or **right half** (for K3).  

**Applicability:**  
Apply the above rules when the inspected color's cards are in the specified half (BOTH_LEFT/BOTH_RIGHT). Unobserved cases (e.g., SPLIT, other halves) remain untested and should be explored further.  

**Cited Trajectory:** H20 (steps 1–4).
