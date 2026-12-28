---
name: state-prediction-q02-h12
description: |
  Skill: Key Rearrangement Rules Based on Color and Branch
---

```markdown
### Skill: Key Rearrangement Rules Based on Color and Branch

**Rules:**
- **K1 (B):**
  - **SPLIT**: Swap the left card with the right card (move left card to right half).
  - **BOTH_LEFT**: Swap the two cards.
  - **BOTH_RIGHT**: Swap the two cards.

- **K2 (G):**
  - **SPLIT**: Swap the right card with the left card (move right card to left half).
  - **BOTH_LEFT**: Swap the two cards.
  - **BOTH_RIGHT**: Swap the two cards.

- **K3 (R):**
  - **SPLIT**: Swap the right card with the left card (move right card to left half).
  - **BOTH_LEFT**: Swap the two cards.
  - **BOTH_RIGHT**: Swap the two cards.

**Applicability:**
- **K1 (B)**: Applied in steps 2 and 3 (SPLIT and BOTH_RIGHT).
- **K2 (G)**: Applied in steps 1 and 6 (SPLIT and SPLIT).
- **K3 (R)**: Applied in step 4 (BOTH_RIGHT).

**Unresolved Cases:**
- The rule for **K2 (G)** in step 1 (SPLIT) results in no visible change in the queue, suggesting a possible alternative explanation (e.g., the rule may involve moving the right card to the left half, but in this case, the G cards remain in their positions). This requires further evidence to confirm.

**Trajectory ID:** H12  
**Observations:**  
- **K1 (B)** swaps cards in SPLIT and BOTH_RIGHT branches.  
- **K2 (G)** swaps cards in SPLIT and moves the right card to the left half.  
- **K3 (R)** swaps cards in BOTH_RIGHT and moves the right card to the left half.  
- The terminal reward confirms the goal was reached within the budget, validating the rules' effectiveness.
```
