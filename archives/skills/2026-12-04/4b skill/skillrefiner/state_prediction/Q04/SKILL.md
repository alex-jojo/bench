---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

When pressing a key:
- If both cards of the inspected color are in the **left half** (positions 1-3): swap them with the card in position 3 (index 3)
- If both cards of the inspected color are in the **right half** (positions 4-6): swap them with the card in position 3 (index 3)
- If cards are **split** (one in each half): move the **right card** to position 3 (left half's end)
- If cards are **BOTH_LEFT**: move both cards to the right half (positions 4-6)
- If cards are **SPLIT**: swap split cards with corresponding cards in the other half (e.g., K3 swaps B cards with a card in the other half when split)
- If cards are **BOTH_RIGHT**: move both cards to the left half (positions 1-3)
- If cards are **SPLIT**: move the right card to position 3 (left half's end)
- If cards are **SPLIT**: swap split cards with corresponding cards in the other half (e.g., K2 swaps G cards with a card in the other half when split)
- If cards are **SPLIT**: swap split cards with corresponding cards in the other half (e.g., K1 swaps R cards with a card in the other half when split)