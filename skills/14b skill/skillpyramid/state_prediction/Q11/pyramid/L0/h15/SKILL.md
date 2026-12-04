---
name: state-prediction-q11-h15
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Observed Rules:**

- **K1 (R):**  
  - **SPLIT** (one red in 1–3, one in 4–6): Swaps the first two cards in the queue.  
    *Evidence:* In trajectory H15, pressing K1 on `[G77, R97, G39, B19, R33, B91]` (red at positions 2 and 5) resulted in `[G39, G77, R97, B19, R33, B91]` (first two cards swapped).  
  - **BOTH_RIGHT** (both red in 4–6): Moves the leftmost red to position 5 and swaps the first two cards in the left half.  
    *Evidence:* In H15, pressing K1 on `[B91, G39, G77, R97, B19, R33]` (red at 4 and 6) resulted in `[B91, B19, G77, R97, G39, R33]` (B19 moved from position 5 to 2, and G39/G77 swapped).

- **K2 (G):**  
  - **BOTH_LEFT** (both green in 1–3): Moves the first green card to position 4 and swaps the second green card with the fourth card.  
    *Evidence:* In H15, pressing K2 on `[G39, G77, R97, B19, R33, B91]` (green at 1 and 2) resulted in `[B91, G39, G77, R97, B19, R33]` (G39 moved to 2, B91 to 1, and R97 to 4).

- **K3 (B):**  
  - **BOTH_LEFT** (both blue in 1–3): Swaps the first card with the fourth card.  
    *Evidence:* In H15, pressing K3 on `[B91, B19, G77, R97, G39, R33]` (blue at 1 and 2) resulted in `[R97, B19, G77, B91, G39, R33]` (B91 moved to 4, R97 to 1).

**Unresolved Cases:**  
- No evidence for **K1 (R)** when **BOTH_LEFT** or **K2 (G)** when **SPLIT** or **BOTH_RIGHT**.  
- No evidence for **K3 (B)** when **SPLIT** or **BOTH_RIGHT**.  

**Applicability:**  
Use the above rules for confirmed cases. For untested scenarios, avoid assumptions.  

**Trajectory Cited:** H15.
