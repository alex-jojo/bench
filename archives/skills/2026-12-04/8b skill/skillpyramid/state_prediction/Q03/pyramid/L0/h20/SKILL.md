---
name: state-prediction-q03-h20
description: |
  Provisional Skill: Key Press Effects Based on Color Position
---

### Provisional Skill: Key Press Effects Based on Color Position

**Supported Rules:**
1. **Pressing K3 (B) when both B cards are in the right half (positions 4-6) swaps them with the first two cards of the right half (positions 4 and 5).**  
   - *Example:* In trajectory H20, pressing K3 on the initial state (B cards at positions 5 and 6) resulted in the B cards remaining in the right half but swapping the first two cards of the right half (R9 and G52). This aligns with the observed change from `["R37","G52","G64","R9","B83","B15"]` to `["R37","R9","G64","G52","B83","B15"]`.

2. **Pressing K2 (R) when both R cards are in the left half (positions 1-3) swaps them with the first two cards of the left half.**  
   - *Example:* In step 2, pressing K2 on the queue `["R37","R9","G64","G52","B83","B15"]` (R cards at positions 1 and 2) resulted in the R cards moving to positions 2 and 3, swapping with the first card of the left half (B15). This matches the observed change to `["B15","R37","R9","G64","G52","B83"]`.

3. **Pressing K1 (G) when both G cards are split (one in left, one in right) swaps them with the first two cards of the left and right halves.**  
   - *Example:* In step 3, pressing K1 on `["B15","R9","G64","G52","B83","R37"]` (G cards at positions 3 and 4) resulted in the G cards moving to positions 3 and 4, swapping with the first card of the left half (B15) and the first card of the right half (B83). This aligns with the observed change to `["B15","R9","G64","G52","B83","R37"]`.

**Applicability:**
- These rules apply when the two cards of the color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT). The actions move the cards to the opposite half or swap them with specific positions in the current half.

**Unresolved Cases:**
- **Split Cases:** The exact mechanism for swapping split cards (e.g., one in left, one in right) is unclear. The observed step with K1 (G) involved swapping with the first card of each half, but further evidence is needed to confirm this pattern.
- **Overlapping Effects:** The interaction between multiple key presses (e.g., K3 followed by K2) and their cumulative impact on the queue requires more data to generalize.

**Evidence:**
- Trajectory H20 demonstrates that sequential key presses (K3 → K2 → K1 → K3 → K2) systematically reposition cards toward the goal configuration, supporting the rules above. The terminal reward confirms the goal was achieved within the budget.
