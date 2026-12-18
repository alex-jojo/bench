---
name: state-prediction-q04-h12
description: |
  Skill: Rearrangement Rules for Keys Based on Color Positions with Reused Atomic Operation
---

### Skill: Rearrangement Rules for Keys Based on Color Positions with Reused Atomic Operation

**Supported Rules:**
1. **Key K2 (G):**
   - **Both in Right (positions 4–6):** Move the rightmost G card to position 1, and the leftmost G card remains at its original position (e.g., from positions 5–6 → 1 and 6).
   - **Split (one in left, one in right):** [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for G | provides: move right card to left half]

2. **Key K1 (R):**
   - **Both in Right (positions 4–6):** Move the rightmost R card to position 1, and the leftmost R card remains in its original position (e.g., from positions 5–6 → 1 and 5).
   - **Split (one in left, one in right):** [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for R | provides: move right card to left half]

3. **Key K3 (B):**
   - **Both in Left (positions 1–3):** Move the rightmost B card to position 1, and the leftmost B card moves to position 2 (e.g., from positions 1 and 4 → 1 and 2).
   - **Split (one in left, one in right):** [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for B | provides: move right card to left half]

**Applicability:**
- These rules are derived from the trajectory **H12**, where key presses altered the queue based on the positions of the color cards. The rules apply when both cards of the color are in the same half (left/right) or split between halves. The observed effects align with moving the rightmost card of the color to specific positions, depending on the key and the initial arrangement.

**Unresolved Cases:**
- The rule for **K3** when both cards are in the right half (positions 4–6) is not tested in the provided trajectory. Similarly, the behavior of **K1** or **K2** when both cards are in the left half (positions 1–3) remains unverified. These cases may require additional observations to confirm.

**Evidence:**
- The trajectory **H12** demonstrates that pressing K2 (G) when both cards are in the right half moves the rightmost G to position 1 (step 1). Pressing K1 (R) when both are in the right half moves the rightmost R to position 1 (step 5). K3 (B) moves the rightmost B to position 1 when both are in the left half (step 4). Split scenarios (e.g., K2 in step 2) show the rightmost card being moved to position 5.
