---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

### BOTH_LEFT
- **K1 (R)**: Swap the two R cards in positions 1-2.
- **K2 (G)**: Swap the two G cards in positions 3-4.
- **K3 (B)**: Swap the two B cards in positions 1-2.

### BOTH_RIGHT
- **K1 (R)**: Swap the two R cards in positions 4-5.
- **K2 (G)**: Swap the two G cards in positions 4-5.
- **K3 (B)**: Swap the two B cards in positions 4-5.

### SPLIT
- **K1 (R)**: Swap the two R cards with middle positions (3-4).
- **K2 (G)**: Move the right G card to the left half.
- **K3 (B)**: Move the right B card to the left of the left B card.

### Exceptions
- **K3 (B) in SPLIT**: If the two B cards are in positions 2 and 5, the queue remains unchanged (H16).

## Key Observations
- H07: K1 (R) in BOTH_LEFT swaps positions 1-2; K2 (G) swaps 3-4; K3 (B) swaps 1-2.
- H11: K2 (G) in BOTH_LEFT swaps positions 2-3 to 1-2.
- H16: K3 (B) in SPLIT leaves queue unchanged when cards are in positions 2-5.
- H02: K3 (B) in SPLIT moves right B to left of left B.
- H15: K2 (G) in SPLIT moves right G to left half.

