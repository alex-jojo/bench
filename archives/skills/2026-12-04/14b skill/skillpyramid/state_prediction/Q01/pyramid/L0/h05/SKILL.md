---
name: state-prediction-q01-h05
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When both R cards are in the **right half** (positions 4–6), pressing K1 **swaps their positions**.  
  - *Evidence:* Step 2 of H05 (R29 at 4, R97 at 6 → swapped to 5 and 6).

- **K2 (B):**  
  - If B cards are **split** (one in left, one in right), pressing K2 **swaps them**.  
    - *Evidence:* Step 1 of H05 (B23 at 3, B74 at 5 → swapped to 3 and 5).  
  - If B cards are **both in the left half** (positions 1–3), pressing K2 **moves the rightmost B card to the right half**.  
    - *Evidence:* Step 4 of H05 (B74 at 2, B23 at 3 → B23 moved to 6).

- **K3 (G):** When both G cards are in the **left half** (positions 1–3), pressing K3 **moves the leftmost G card to the right half**.  
  - *Evidence:* Step 3 of H05 (G47 at 1, G64 at 2 → G47 moved to 6).

**Unresolved Cases:**  
- The exact behavior of K3 when G cards are split or both in the right half is **untested**.  
- The behavior of K2 when B cards are both in the right half is **untested**.  
- The behavior of K1 when R cards are split is **untested**.

**Applicability:**  
This skill applies to the observed conditions in trajectory H05. It assumes the above rules hold consistently but acknowledges that further testing is needed to confirm.
