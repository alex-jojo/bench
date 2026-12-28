---
name: state-prediction-q03-h10
description: |
  Skill: Key Rearrangement Rules for Q03
---

```markdown
### Skill: Key Rearrangement Rules for Q03

**Supported Rules:**
- **K1 (Green):** When cards are **SPLIT** (one in first half, one in second), the **left card** moves to the first half (specifically, position 3 in the first step), and the **right card** remains in the second half.
- **K2 (Red):** When cards are **SPLIT**, the **left card** moves to the first half (position 2 in the first step, then 3 in the next), and the **right card** remains in the second half.
- **K3 (Blue):** When both cards are in the **BOTH_RIGHT** (second half), the **left card** moves to the first half (position 2), and the **right card** remains in the second half.

**Applicability:**
- These rules apply to the observed cases in trajectories H10, where key presses resulted in specific card movements based on the color's inspection and the cards' initial positions.
- **Unresolved Cases:** No evidence exists for **BOTH_LEFT** scenarios (both cards in first half), so rules for such cases remain untested.

**Evidence:**
- **H10 Step 1:** K3 (Blue) with BOTH_RIGHT → Blue cards at positions 4 and 6 → after move: positions 2 and 6.
- **H10 Step 2:** K1 (Green) with SPLIT → Green cards at 1 and 4 → after move: positions 3 and 4.
- **H10 Step 3:** K2 (Red) with SPLIT → Red cards at 1 and 5 → after move: positions 2 and 5.
- **H10 Step 4:** K2 (Red) with SPLIT → Red cards at 2 and 5 → after move: positions 3 and 5.

**Unconfirmed Possibilities:**
- Rules for **BOTH_LEFT** (both cards in first half) are not tested in this instance.
- The exact mechanism for moving the left card to the first half (e.g., position 2, 3, or 4) in **BOTH_RIGHT** or **SPLIT** cases remains unspecified beyond the observed examples.
```
