---
name: state-prediction-q12-h03
description: |
  Skill for Instance Q12
---

### Skill for Instance Q12

**Supported Rules:**

1. **K1 (B):**  
   - *When both B cards are in the left half (positions 1–3), press K1 to swap the second B card (position 2) with position 4.*  
   - **Evidence:** Trajectory H03, Step 1: `[B63, B44, R78, G71, R33, G62]` → `[B63, G71, R78, B44, R33, G62]` (B44 moved from position 2 to 4).

2. **K2 (G):**  
   - *When both G cards are in the left half (positions 1–3), press K2 to swap positions 1 and 2.*  
   - *When G cards are split (one in left, one in right), press K2 to swap positions 3 and 6.*  
   - **Evidence:**  
     - Trajectory H03, Step 4: `[R78, G71, G62, B44, R33, B63]` → `[G71, G62, B44, R33, B63, R78]` (positions 1 and 2 swapped).  
     - Trajectory H03, Step 2: `[B63, G71, R78, B44, R33, G62]` → `[B63, G71, G62, B44, R33, R78]` (positions 3 and 6 swapped).

3. **K3 (R):**  
   - *When both R cards are in the right half (positions 4–6), press K3 to swap positions 1 and 6.*  
   - **Evidence:** Trajectory H03, Step 3: `[B63, G71, G62, B44, R33, R78]` → `[R78, G71, G62, B44, R33, B63]` (positions 1 and 6 swapped).

**Unresolved Cases:**  
- No evidence for K1 when B cards are split or in the right half.  
- No evidence for K3 when R cards are split or in the left half.  
- K2 behavior for other split or both-half cases (e.g., both G cards in the right) is untested.

**Applicability:**  
Apply the above rules based on the current positions of the inspected color's cards. Avoid untested configurations.
