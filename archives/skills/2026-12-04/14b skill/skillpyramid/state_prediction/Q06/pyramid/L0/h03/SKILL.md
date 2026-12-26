---
name: state-prediction-q06-h03
description: |
  Provisional Skill for Instance Q06
---

### Provisional Skill for Instance Q06

**Observed Rules:**

1. **K1 (G - Green):**
   - **BOTH_RIGHT** (both G cards in positions 4–6): Swap positions 1 and 3 of the left half.  
     *Example:* Trajectory H03, Step 1: `[B27, R80, B86, ...]` → `[B86, B27, R80, ...]`.
   - **SPLIT** (G cards in positions 1 and 6): Reverse the right half (positions 4–6).  
     *Example:* Trajectory H03, Step 3: `[..., R80, R53, G84]` → `[..., G84, R53, R80]`.

2. **K3 (R - Red):**
   - **BOTH_RIGHT** (both R cards in positions 4–6): Reverse the right half (positions 4–6).  
     *Example:* Trajectory H03, Step 4: `[G84, R53, R80]` → `[R53, R80, G84]`.
   - **SPLIT** (R cards in positions 3 and 4): Swap the two R cards (positions 3 and 4) and swap positions 1 and 6.  
     *Example:* Trajectory H03, Step 2: `[B86, ..., R53, G84, G94]` → `[G94, ..., R80, R53, G84]`.

3. **K2 (B - Blue):**
   - **BOTH_LEFT** (both B cards in positions 1–3): Swap the first element (position 1) with the fourth element (position 4), and shift B cards to positions 2 and 3.  
     *Example:* Trajectory H03, Step 5: `[G94, B86, B27, R53, ...]` → `[R53, G94, B86, B27, ...]`.

**Unresolved Cases:**
- No observations for K1 (G) in **BOTH_LEFT** or K2 (B) in **BOTH_RIGHT/SPLIT**.
- No evidence for K3 (R) in **BOTH_LEFT**.
- The effect of K2 (B) in **BOTH_LEFT** is inferred from a single step; further testing is needed to confirm.

**Applicability:**
- Apply the observed rules for the recorded cases. For unobserved cases (e.g., K1 in BOTH_LEFT), avoid assumptions and treat as unresolved.
