---
name: state-prediction-q04-h12
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**
- **K2 (G):**
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, pressing K2 moves the *first* green card to the front and the *second* to the end, shifting the rest left (e.g., H12 Step 1: G24→1, G17→6).
  - **SPLIT**: When green cards are split (one in 1–3, one in 4–6), pressing K2 swaps the two non-green cards in the middle (e.g., H12 Step 2: R26 and R48 swapped).
- **K1 (R):**
  - **BOTH_RIGHT**: When both red cards are in positions 4–6, pressing K1 moves the *first* red card to the front and the *second* to position 5, while the first blue card (if in position 1) moves to the end (e.g., H12 Step 5: R48→1, R26→5, B97→6).
  - **SPLIT**: When red cards are split, pressing K1 swaps the red cards and moves the blue card from position 5 to position 3 (e.g., H12 Step 3: R26 and R48 swapped, B97→3).
- **K3 (B):**
  - **BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K3 swaps the first blue card with the first non-blue card (e.g., H12 Step 4: G24 and B10 swapped, B97→1).

**Unresolved Cases:**
- No evidence for K2's effect when green cards are in the left half (BOTH_LEFT) or for K3's effect when blue cards are split.
- K1's behavior when red cards are in the left half (BOTH_LEFT) is untested.

**Applicability:**
- These rules align with the trajectory H12's transitions. They are provisional and require further validation to confirm consistency.
