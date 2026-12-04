---
name: state-prediction-q10-h17
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Key Actions and Observed Rearrangement Rules:**

1. **K1 (G):**
   - **BOTH_RIGHT**: When both green cards are in positions 4–6, press K1 to move the first right-half card (position 4) to the end of the queue, shifting the remaining right-half cards left.  
     *Evidence*: Trajectory H17, step 1: `[R72, B34, R35, B88, G70, G51]` → `[R72, B34, R35, G70, G51, B88]` (B88 moved to position 6).
   - **SPLIT**: When green cards are split (one in left, one in right), press K1 to move the left green card to the front.  
     *Evidence*: Trajectory H17, step 3: `[R72, R35, G70, G51, B88, B34]` → `[G70, R35, R72, G51, B88, B34]` (G70 moved from position 3 to 1).

2. **K2 (B):**
   - **SPLIT**: When blue cards are split (one in left, one in right), press K2 to move the left blue card to the end of the queue.  
     *Evidence*: Trajectory H17, step 2: `[R72, B34, R35, G70, G51, B88]` → `[R72, R35, G70, G51, B88, B34]` (B34 moved to position 6).
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, press K2 to swap the first two elements of the right half (positions 4 and 5).  
     *Evidence*: Trajectory H17, step 6: `[B34, B88, G70, R35, R72, G51]` → `[B34, B88, R72, R35, G70, G51]` (R35 and R72 swapped in positions 4–5).

3. **K3 (R):**
   - **SPLIT**: When red cards are split (one in left, one in right), press K3 to swap the first two elements (positions 1–2) with the last two (positions 5–6).  
     *Evidence*: Trajectory H17, step 5: `[G51, G70, R35, R72, B88, B34]` → `[B34, B88, G70, R35, R72, G51]` (positions 1–2 and 5–6 swapped).

**Unresolved Cases:**
- **K1 (G)**: Effects for **BOTH_LEFT** (both green cards in positions 1–3) are untested.
- **K2 (B)**: Effects for **BOTH_RIGHT** (both blue cards in positions 4–6) are untested (only observed in step 4, but no clear pattern yet).
- **K3 (R)**: Effects for **BOTH_LEFT** or **BOTH_RIGHT** are untested (only observed in split case).

**Applicability:**  
Use the above rules for the observed cases. Avoid assuming universal rules (e.g., "always swap first two with last two for K3") without further evidence.
