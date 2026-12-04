---
name: state-prediction-q12-h07
description: |
  Skill for Instance Q12
---

### Skill for Instance Q12

**Supported Rules:**
- **K1 (B):** When both B cards are in the left half (positions 1–3), pressing K1 swaps the cards at **positions 2 and 4** (e.g., steps 1 and 5 of H07).
- **K2 (G):** 
  - When both G cards are in the left half (positions 1–3), pressing K2 **swaps the entire left and right halves** (step 3 of H07).
  - When both G cards are in the right half (positions 4–6), pressing K2 **swaps the first card of the left half (position 1) with the first card of the right half (position 4)** (step 7 of H07).
- **K3 (R):** No clear pattern is observed for R cards in this trajectory. No split or same-half cases are tested.

**Applicability:**
- Apply the above rules when the color’s two cards are in the same half (left/right) or split. For K1 and K2, the rules are confirmed by H07’s steps. For K3, no conclusive evidence exists.

**Unresolved Cases:**
- **K1 (B):** Behavior when B cards are split (one in left, one in right) is untested.
- **K3 (R):** Behavior when R cards are in the same half (BOTH_LEFT or BOTH_RIGHT) or split is untested.

**Evidence:**
- Confirmed by H07 steps 1, 3, 5, and 7.
