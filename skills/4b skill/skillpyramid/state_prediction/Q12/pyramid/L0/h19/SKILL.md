---
name: state-prediction-q12-h19
description: |
  Skill: Color-Specific Rearrangement Rules for Keys
---

```markdown
### Skill: Color-Specific Rearrangement Rules for Keys

**Rules for Key Presses:**

- **K1 (Blue):**
  - **BOTH_LEFT (both cards in positions 1–3):** Swap the two blue cards.
  - **BOTH_RIGHT (both cards in positions 4–6):** Move both blue cards left by one position.
  - **SPLIT (one card in each half):** Move the left blue card left and the right blue card right.

- **K2 (Green):**
  - **BOTH_LEFT (both cards in positions 1–3):** Move the left green card to the right and the right green card to the end.
  - **BOTH_RIGHT (both cards in positions 4–6):** No change (do nothing).

- **K3 (Red):**
  - **BOTH_LEFT (both cards in positions 1–3):** Swap the two red cards.
  - **BOTH_RIGHT (both cards in positions 4–6):** Not tested (no observed presses).

**Observations:**
- **Trajectory H19** shows that K2 (green) in **BOTH_LEFT** moves green cards to the end, while K3 (red) in **BOTH_LEFT** swaps red cards.
- **K1 (blue)** in **BOTH_RIGHT** moves blue cards left, and in **SPLIT** shifts cards to align with the goal's structure.
- **K2 (green)** in **BOTH_RIGHT** has no effect, suggesting a rule to leave cards unchanged when both are in the second half.
- **Terminal reward 0** indicates the goal was not reached within the budget (5 steps), despite correct individual steps (e.g., K3 swaps red cards).

**Unresolved Cases:**
- **K2 (green)** in **BOTH_RIGHT** (step 4): No change observed, but this could be a rule to leave cards unchanged, or an exception.
- **K1 (blue)** in **BOTH_RIGHT** (step 3): Moving blue cards left by one position, but this rule is not tested elsewhere.

**Supported Rules:**
- Swapping cards when both are in the same half (BOTH_LEFT for K1, K3; BOTH_RIGHT for K2).
- Moving cards to the end or left based on their initial positions for K2 (green) and K1 (blue).
- No change for K2 (green) in BOTH_RIGHT.
```
