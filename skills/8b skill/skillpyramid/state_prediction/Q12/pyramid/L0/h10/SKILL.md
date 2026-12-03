---
name: state-prediction-q12-h10
description: |
  General color-position rearrangement rule for key presses
---

### Skill: Rearrangement Based on Color and Position

[reuse skill: state-prediction-q12-h10 | when: color-position case | provides: general rearrangement rule]

**Rules:**
- **When pressing a key assigned to a color (C):**
  - **If both cards of color C are in the left half (positions 1–3):** Move them to the right half (positions 4–6).
  - **If both cards of color C are in the right half (positions 4–6):** Move them to the left half (positions 1–3).
  - **If the cards are split (one in left, one in right):** Move the right card to the left half (positions 1–3).

**Applicability:**
- This rule applies consistently across all observed cases in trajectory H10. For example:
  - **K3 (Red):** 
    - Step 1 (split): Moved right red card (R20) to left half.
    - Step 4 (both right): Moved both red cards to left half.
  - **K1 (Blue):**
    - Step 2 (both left): Moved blue cards to right half.
    - Step 5 (both right): Moved blue cards to left half.
  - **K2 (Green):**
    - Step 3 (split): Moved right green card (G80) to left half.

**Unresolved Cases:**
- **Exact swapping mechanics:** The trajectory does not clarify how specific cards are swapped (e.g., which card in the opposite half is replaced). This could vary depending on the queue’s state, but the observed pattern aligns with the above rules.

**Citations:**
- Trajectory H10 demonstrates the rules for K1, K2, and K3 across all cases (split, both left, both right). The terminal reward (1) confirms the skill’s validity in achieving the goal within the budget.
