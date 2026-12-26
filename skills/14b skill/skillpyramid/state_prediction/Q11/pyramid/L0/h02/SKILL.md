---
name: state-prediction-q11-h02
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**

1. **K2 (G inspection) with BOTH_RIGHT:**
   - *Action:* Rotate the entire queue left once (move the first card to the end).
   - *Evidence:* In trajectory H02, step 1: initial queue `[B81, B50, R51, G40, G35, R56]` → after pressing K2 (both G cards in positions 4 and 5), the queue becomes `[B50, R51, G40, G35, R56, B81]`. This matches a left rotation of the entire queue.

2. **K1 (R inspection) with SPLIT:**
   - *Action:* Unclear and inconsistent based on evidence. Two observed outcomes:
     - Step 2: Rotated the left half (positions 1-3) **right once**.
     - Step 3: Rotated the left half (positions 1-3) **left once**.
   - *Conclusion:* The rule for K1 with SPLIT cannot be determined definitively from the given trajectory. Further evidence is needed to resolve this ambiguity.

3. **K3 (B inspection) with SPLIT:**
   - *Action:* Unclear. In step 4, the before state was `[R51, G40, B50, G35, R56, B81]` (B cards at positions 3 and 6). After pressing K3, the queue became `[R51, B50, G35, R56, B81, G40]`. This suggests swapping the B card in the left half (position 3) with the G card in the right half (position 4), but this is speculative.

**Applicability:**
- Use **K2 with BOTH_RIGHT** to rotate the queue left once.
- Avoid assuming a fixed rule for **K1 with SPLIT** without further evidence.
- **K3 with SPLIT** requires additional testing to confirm its behavior.

**Unresolved Cases:**
- The rule for **K1 with SPLIT** remains ambiguous due to conflicting outcomes in trajectory H02 (steps 2 and 3).
- The exact behavior of **K3 with SPLIT** is not conclusively determined from the provided data.

**Trajectory Cited:** H02 (steps 1–4).
