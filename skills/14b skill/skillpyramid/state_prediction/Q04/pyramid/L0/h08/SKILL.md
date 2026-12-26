---
name: state-prediction-q04-h08
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**
- **K1 (R):**
  - **BOTH_LEFT:** When both red cards are in positions 1–3, swap the green cards in positions 4 and 5.  
    *Evidence:* Step 4 (trajectory H08), where pressing K1 on `[R59, B54, R53, B18, G23, G93]` resulted in `[R59, B54, R53, G23, G93, B18]` (G23 and G93 swapped).
  - **SPLIT:** When red cards are split (one in 1–3, one in 4–6), move the right red card to position 4 and the left green card (position 3) to position 6.  
    *Evidence:* Step 2 (trajectory H08), where pressing K1 on `[R59, B54, G23, G93, R53, B18]` resulted in `[R59, B54, G93, R53, B18, G23]`.

- **K2 (G):**
  - **SPLIT:** When green cards are split (e.g., positions 3 and 6), swap them.  
    *Evidence:* Step 3 (trajectory H08), where pressing K2 on `[R59, B54, G93, R53, B18, G23]` resulted in `[R59, B54, R53, B18, G23, G93]` (G93 and G23 swapped).

- **K3 (B):**
  - **SPLIT:** When blue cards are split (e.g., positions 2 and 4 or 2 and 6), move the right blue card to the end (position 6) and swap with the card in the rightmost position of the same half.  
    *Evidence:* Step 1 (trajectory H08) moved B18 (position 4) to 6, swapping with G93 (position 6). Step 5 moved B18 (position 6) to 5, swapping with G23 (position 5).

**Unresolved Cases:**
- **K3 (B):** The exact rule for SPLIT when blue cards are in different halves (e.g., positions 2 and 6 vs. 2 and 4) is not fully consistent, but the trajectory shows swaps with the rightmost card in the same half. Further testing is needed to confirm generalization.

**Applicability:**
- Apply the above rules based on the positions of the inspected color’s cards before each press. If the rule is untested (e.g., K3 with both blue cards in positions 4–6), avoid assumptions.
