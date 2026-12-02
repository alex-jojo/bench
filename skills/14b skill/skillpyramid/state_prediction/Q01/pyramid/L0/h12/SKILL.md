---
name: state-prediction-q01-h12
description: |
  Provisional Skill for Instance Q01
---

### Provisional Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When the two R cards are **split** (one in left half, one in right), move the **right R card to the front** and the **left R card to position 4**.  
  - *Evidence:* Trajectory H12, step 2: R cards were at positions 3 (left) and 6 (right). After pressing K1, R28 (right R) moved to position 1, and R66 (left R) moved to position 4.

- **K2 (B):** When both B cards are in the **left half (BOTH_LEFT)**, move the **rightmost B to the front of the left half** and the **other B to the end**.  
  - *Evidence:* Trajectory H12, step 3: B cards were at positions 2 and 3 (left half). After pressing K2, B89 (rightmost B) moved to position 2, and B65 moved to position 6.

- **K3 (G):** When both G cards are in the **right half (BOTH_RIGHT)**, **swap them**.  
  - *Evidence:* Trajectory H12, step 1: G cards were at positions 4 and 5 (right half). After pressing K3, G8 and G37 swapped positions.

**Unresolved Cases:**
- **K1 (R):** Effects when both R cards are in the left/right half (BOTH_LEFT/BOTH_RIGHT) are untested.  
- **K2 (B):** Effects when B cards are in the right half (BOTH_RIGHT) or split (one in each half) are untested. In H12, pressing K2 when B cards were split (step 4) had no effect, but this may not be a general rule.  
- **K3 (G):** Effects when G cards are split or in the left half are untested.

**Applicability:**  
Use the above rules for their respective conditions. Avoid assuming behavior for untested cases (e.g., K1 with BOTH_LEFT/BOTH_RIGHT, K2 with split or BOTH_RIGHT, K3 with split/BOTH_LEFT).
