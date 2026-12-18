---
name: q08-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Green) rules
- **BOTH_LEFT**: Right G card moves to position 6 (Q08/H01 step 2, Q08/H12 step 6)
- **BOTH_RIGHT**: Left G card moves to position 1 (Q08/H01 step 2, Q08/H12 step 4)
- **SPLIT**: Left G card moves to position 4 (Q08/H18 step 5), right G card moves to front (Q08/H20 step 3)

## K2 (Red) rules
- **BOTH_LEFT**: Both R cards shift right by one (Q08/H12 step 3, Q08/H13 step 1)
- **BOTH_RIGHT**: No change (Q08/H12 step 5, Q08/H17 step 5)
- **SPLIT**: Right R card moves left (Q08/H12 step 2, Q08/H16 step 1); left R card moves right if both cards are in positions 1/4 (Q08/H11 step 2)

## K3 (Blue) rules
- **BOTH_LEFT**: Right B card moves to position 6 (Q08/H01 step 6, Q08/H15 step 2)
- **BOTH_RIGHT**: No change (Q08/H13 step 3) or swaps first and third elements (Q08/H17 step 4) - **unresolved**
- **SPLIT**: Left B card moves to position 2, right B card moves to position 6 (Q08/H10 step 3, Q08/H16 step 6) - conflicting with Q08/H01 step 4 (right B to front)

## Unresolved cases
- K3 in BOTH_RIGHT: Conflicting effects between no change (Q08/H13) and element swap (Q08/H17)
- K2 in SPLIT: No effect in Q08/H18 step 4 when cards are already in target positions
- K3 in SPLIT: Right B card moves to position 3 (Q08/H16) vs. position 6 (Q08/H10)

