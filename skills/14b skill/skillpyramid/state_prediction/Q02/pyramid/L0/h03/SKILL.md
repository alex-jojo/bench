---
name: state-prediction-q02-h03
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Key Rules Observed:**

1. **K3 (R - Red):**  
   - **Condition:** Both red cards are in the left half (positions 1–3).  
   - **Action:** Rotate the first three elements **left by two positions** (e.g., `[A, B, C]` → `[C, A, B]`).  
   - **Evidence:** Steps 1–2 of trajectory H03.  
   - **Unresolved:** Effects when red cards are split or both in the right half are untested.

2. **K1 (B - Blue):**  
   - **Condition:** Both blue cards are in the right half (positions 4–6).  
   - **Action:** Move the blue cards to **positions 3 and 5** (e.g., `[..., B1, ..., B2]` → `[..., B1, ..., B2, ...]` → `[..., B1, ..., B2]` shifted to positions 3 and 5).  
   - **Evidence:** Step 3 of H03.  
   - **Unresolved:** Effects when blue cards are split (one left, one right) are partially observed (step 4 of H03 moves the left blue card to position 4, but the rule is not fully confirmed).

3. **K2 (G - Green):**  
   - **Condition:** Both green cards are in the left half (positions 1–3).  
   - **Action:** Move the second green card to the **end of the queue** (position 6).  
   - **Evidence:** Final step of H03.  
   - **Unresolved:** Effects when green cards are split or both in the right half are untested.

**Applicability:**  
- Apply the above rules based on the positions of the inspected color’s cards before each key press.  
- **Unresolved Cases:** No evidence for K1 when blue cards are both left, K2 when green cards are split, or K3 when red cards are split or both right.  

**Trajectory Evidence:**  
- H03 confirms rules for K3 (left red), K1 (right blue), and K2 (left green).  
- The terminal reward of 1 in H03 validates the effectiveness of these rules in this context.
