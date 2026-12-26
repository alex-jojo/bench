---
name: state-prediction-q03-h09
description: |
  Skill for Instance Q03
---

### Skill for Instance Q03

**Supported Rules:**

- **K1 (G):** When both G cards are in the **left half (positions 1–3)**, the **first card** is swapped with the **first card in the right half** (position 5).  
  - *Evidence:* Trajectory H09, Step 1: G96/G95 in positions 2–3 → R12 (position 1) swapped with B68 (position 5).

- **K3 (B):** When both B cards are **split (one in left, one in right)**, the **left B** moves to the **right half**, and the **right B** moves to the **left half**, with the rest of the queue shifting left.  
  - *Evidence:* Trajectory H09, Step 2: B68 (position 1) and B46 (position 6) → B46 moves to position 5, B68 to position 6; R12/G96/G95/R35 shift left.

- **K2 (R):** When both R cards are in the **left half (positions 1–3)**, the **first and last cards** are swapped.  
  - *Evidence:* Trajectory H09, Step 5: R12 (position 2) and R35 (position 3) → B68 (position 1) and B46 (position 6) swapped.

**Unresolved Cases:**  
- K1 on **BOTH_RIGHT** or **SPLIT** G cards.  
- K3 on **BOTH_LEFT** or **BOTH_RIGHT** B cards (other than Step 3, where B cards were in positions 5–6 and the effect was unclear).  
- K2 on **BOTH_RIGHT** R cards.

**Applicability:**  
These rules apply to the observed configurations in H09. Unconfirmed scenarios require further testing.
