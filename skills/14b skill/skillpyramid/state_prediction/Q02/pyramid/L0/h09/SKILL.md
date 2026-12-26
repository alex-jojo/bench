---
name: state-prediction-q02-h09
description: |
  Skill for Instance Q02
---

### Skill for Instance Q02

**Observed Rules for Key Actions:**

1. **K1 (B color):**
   - **SPLIT** (B cards in positions 1-3 and 4-6):  
     Rearrange the queue by taking the first element of the second half (position 4) to the front, followed by the first half (positions 1-3), then the remaining elements of the second half (positions 5-6).  
     *Example:* In trajectory H09, pressing K1 with SPLIT (B cards at positions 2 and 4) transformed `[R20, B60, R53, B58, G44, G65]` → `[B58, R20, B60, R53, G44, G65]` (source order: [4, 1, 2, 3, 5, 6]).
   - **BOTH_LEFT** (B cards in positions 1-3):  
     Swap positions 2 and 5.  
     *Example:* In trajectory H09, pressing K1 with BOTH_LEFT (B cards at positions 1 and 3) transformed `[B58, R20, B60, G44, G65, R53]` → `[B58, G65, B60, G44, R20, R53]` (source order: [1, 5, 3, 4, 2, 6]).

2. **K2 (G color):**
   - **SPLIT** (G cards in positions 1-3 and 4-6):  
     Swap positions 3 and 6.  
     *Example:* In trajectory H09, pressing K2 with SPLIT (G cards at positions 3 and 5) transformed `[R20, B60, G65, B58, G44, R53]` → `[R20, B60, R53, B58, G44, G65]` (source order: [1, 2, 6, 4, 5, 3]).

3. **K3 (R color):**
   - **SPLIT** (R cards in positions 1-3 and 4-6):  
     Move the R card from position 4 to position 6, shifting the second half elements up (positions 5 and 6 move to 4 and 5).  
     *Example:* In trajectory H09, pressing K3 with SPLIT (R cards at positions 2 and 4) transformed `[B58, R20, B60, R53, G44, G65]` → `[B58, R20, B60, G44, G65, R53]` (source order: [1, 2, 3, 5, 6, 4]).

**Applicability & Unresolved Cases:**
- These rules are derived from the single trajectory H09 and apply to the observed branches (SPLIT, BOTH_LEFT).  
- **Unresolved:** No evidence for other branches (e.g., K1 with BOTH_RIGHT) or alternative rules. A single example does not confirm these as universal.  
- **Untested Possibilities:** The effect of K1 on BOTH_RIGHT, K2 on BOTH_LEFT/BOTH_RIGHT, and K3 on BOTH_LEFT/BOTH_RIGHT remain unverified.  

**Terminal Outcome:** The trajectory failed to reach the goal, but the observed steps align with the above rules. Further testing is needed to confirm consistency.
