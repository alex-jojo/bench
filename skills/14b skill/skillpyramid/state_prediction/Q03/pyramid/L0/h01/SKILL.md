---
name: state-prediction-q03-h01
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Key Observations from Trajectory H01:**

1. **K2 (Red)**:
   - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K2 swaps the first two positions with the last two (e.g., step 1: `[R82, R53, ...]` → `[B48, R82, R53, ...]` after swapping with B cards in positions 5–6).
   - **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K2 swaps the fourth and fifth elements (e.g., step 5: `[R53, R82]` in positions 4–5 → `[R53, R82]` remain, but G cards shift).

2. **K1 (Green)**:
   - **BOTH_LEFT**: When both G cards are in positions 1–3, pressing K1 swaps the first element with the fifth (e.g., step 6: `[G17, G36, ...]` → `[R82, G17, G36, ...]` after swapping with R82 in position 5).

3. **K3 (Blue)**:
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K3 swaps the third and fourth elements (e.g., step 3: `[R82, R53]` in positions 3–4 → `[G17, R53]` after K3 press).
   - **SPLIT**: When B cards are split (one in 1–3, one in 4–6), pressing K3 swaps the first B (position 2) with the first position (e.g., step 7: `[B52]` in position 2 → `[B52]` in position 1).

**Applicability:**
- These rules are **provisional** and based on the single trajectory H01. They are **not confirmed** to be universal (e.g., K2's "BOTH_LEFT" behavior may vary in other states).
- **Unresolved Cases**: 
  - K2's effect when R cards are split (not observed in H01).
  - K3's effect when B cards are in BOTH_RIGHT (not tested).

**Citations:**
- **K2 BOTH_LEFT**: Steps 1–2 (trajectory H01).
- **K1 BOTH_LEFT**: Step 6 (trajectory H01).
- **K3 BOTH_LEFT/SPLIT**: Steps 3–7 (trajectory H01).
