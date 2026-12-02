---
name: state-prediction-q10-h14
description: |
  Skill: Key-Color Rearrangement Rules
---

```markdown
# Skill: Key-Color Rearrangement Rules

## Supported Rules
1. **BOTH_LEFT**: When both cards of the key's color are in positions 1–3, they are moved to the left half (positions 1–3) by swapping adjacent positions if possible.
2. **BOTH_RIGHT**: When both cards are in positions 4–6, they are moved to the right half (positions 4–6) by swapping adjacent positions if possible.
3. **SPLIT**: When one card is in the left half and the other in the right, the cards are swapped with adjacent positions if possible. If a card is at the end of a half, no change occurs.

## Applicability
- **K1 (G)**: Both cards in the right half (positions 4–6) are moved to the right half. For example, G74 (position 4) moves to 5, and G32 (position 6) remains.
- **K3 (R)**: Split cards (positions 1 and 4) are swapped with adjacent positions, moving R18 to 2 and R39 to 5. Repeated splits (positions 2 and 5) result in R18 moving to 1 and R39 to 4.
- **K2 (B)**: Split cards (positions 3 and 6) are swapped with adjacent positions. B9 (position 3) moves to 4, but B28 (position 6) cannot move further, so the queue remains unchanged.

## Unresolved Cases
- **BOTH_LEFT**: The trajectory does not include a case where both cards are in the left half. The rule is inferred from the observed behavior of split and right-half cards.
- **Edge Cases**: If a card is at the end of a half (e.g., position 3 in the left half), swapping with adjacent positions may not be possible, leading to no change.

## Evidence
- **Trajectory H14**: The steps show consistent movement of cards based on their initial positions relative to the key's color. For example, K3 (R) swaps split cards (positions 1–4) and (2–5) into adjacent positions.
- **Terminal Reward**: The goal was reached within the budget (6 presses), confirming the rules’ effectiveness in achieving the target queue.

## Untested Possibility
- **BOTH_LEFT Rule**: The rule for moving both cards in the left half is not tested in the provided trajectory. It may require additional steps to validate.
```
