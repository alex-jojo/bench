---
name: state-prediction-q03-h15
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Supported Rules:**
- **K1 (G):** When both G cards are in the right half (positions 4–6), pressing K1 moves each G card **left by one position**.  
  - *Evidence:* Trajectory H15 steps 5 and 6, where G cards shifted from positions 5–6 → 4–5 → 3–4 on consecutive K1 presses.  
- **K2 (R):**  
  - *Both in right half (positions 4–6):* Pressing K2 swaps the two R cards with positions 2 and 4.  
    - *Evidence:* Trajectory H15 step 3: R54 (pos 4), R88 (pos 6) → R88 (pos 2), R54 (pos 4).  
  - *Split (one in left, one in right):* Pressing K2 moves the **left R card to position 3**.  
    - *Evidence:* Trajectory H15 step 4: R88 (pos 2), R54 (pos 4) → R88 (pos 3), R54 (pos 4).  
- **K3 (B):** When split (one in left, one in right), pressing K3 moves the **left B card to position 1** and the **right B card to position 3**.  
  - *Evidence:* Trajectory H15 step 1: B71 (pos 2), B77 (pos 4) → B71 (pos 1), B77 (pos 3).  

**Unresolved Cases:**  
- K1 (G): Effects for *both in left half* or *split* (one in left, one in right) are untested.  
- K2 (R): Effects for *both in left half* are untested.  
- K3 (B): Effects for *both in left half* or *both in right half* are untested.  

**Note:** The same key and case always apply the same rearrangement rule (e.g., K1’s left-shift rule for both-right G cards). Unobserved cases remain hypotheses.
