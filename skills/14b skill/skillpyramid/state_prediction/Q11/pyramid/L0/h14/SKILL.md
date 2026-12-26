---
name: state-prediction-q11-h14
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**

1. **K1 (R color):**
   - **BOTH_LEFT (R cards in positions 1–3):** Swap positions 4 and 5.
     - *Observed in step 6: After pressing K1 on ["G30","R99","R39","B14","B6","G10"], positions 4 and 5 (B14, B6) are swapped.*
   - **SPLIT (R cards in both halves):** Move left R to position 2, right R to position 3, and shift position 3's card to position 1.
     - *Observed in step 2: Pressing K1 on ["R39","B6","G30","G10","B14","R99"] moves R39 (position 1) to position 2, R99 (position 6) to position 3, and G30 (position 3) to position 1.*
   - **BOTH_RIGHT (R cards in positions 4–6):** Swap positions 2 and 5.
     - *Observed in step 4: Pressing K1 on ["G30","B6","G10","B14","R99","R39"] swaps positions 2 (B6) and 5 (R99).*

2. **K2 (G color):**
   - **BOTH_LEFT (G cards in positions 1–3):** Swap positions 1 and 6, and positions 2 and 5.
     - *Observed in step 1: Pressing K2 on ["B6","G30","G10","B14","R99","R39"] swaps positions 1 (B6) and 6 (R39), and positions 2 (G30) and 5 (R99).*

3. **K3 (B color):**
   - **SPLIT (B cards in both halves):** Swap positions 2 and 3, and positions 5 and 6.
     - *Observed in step 3: Pressing K3 on ["G30","R39","B6","G10","B14","R99"] swaps positions 2 (R39) and 3 (B6), and positions 5 (B14) and 6 (R99).*
   - **BOTH_RIGHT (B cards in positions 4–6):** Swap positions 3 and 6.
     - *Observed in step 5: Pressing K3 on ["G30","R99","G10","B14","B6","R39"] swaps positions 3 (G10) and 6 (R39).*

**Unresolved Cases:**
- **K2 (G color):** No evidence for SPLIT or BOTH_RIGHT branches in this trajectory. These cases remain untested.
- **K3 (B color):** No evidence for BOTH_LEFT branch in this trajectory. Its behavior is unresolved.

**Applicability:**
- These rules apply to the observed transitions in trajectory **H14**. Unconfirmed branches (e.g., K2 SPLIT, K3 BOTH_LEFT) require further testing.
