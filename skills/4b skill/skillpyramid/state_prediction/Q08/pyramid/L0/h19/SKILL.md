---
name: state-prediction-q08-h19
description: |
  Skill Output
---

### Skill Output

**Rules Supported:**

- **K2 (Red):**
  - **BOTH_LEFT**: When both Red cards are in positions 1–3, swap their positions (e.g., positions 1 ↔ 2, 3 ↔ 4).
  - **BOTH_RIGHT**: When both Red cards are in positions 4–6, leave them unchanged.

- **K1 (Green):**
  - **BOTH_LEFT**: When both Green cards are in positions 1–3, move one to the second half (e.g., position 3 → 6).
  - **SPLIT**: When one Green card is in positions 1–3 and the other in 4–6, swap them to opposite halves (e.g., position 2 ↔ 6).

- **K3 (Blue):**
  - **BOTH_LEFT**: When both Blue cards are in positions 1–3, leave them unchanged.

**Unresolved Cases:**
- For K1, the exact mechanism for moving Green cards from the first half to the second half (e.g., position 3 → 6) is not fully defined by the evidence. Alternative explanations (e.g., swapping with a specific card) remain possible.

**Terminal Outcome:**
- The goal was not reached within the budget (reward = 0). Failed episodes may contain correct steps (e.g., K2 swaps Red cards in the first step).

**Trajectory ID:** H19  
**Observations:**  
- K2 swaps Red cards when both are in the first half.  
- K1 moves Green cards between halves based on their initial positions.  
- K3 does not alter Blue cards when both are in the first half.  

This skill defines the observed rules for key presses and highlights unresolved ambiguities in the Green card rearrangement.
