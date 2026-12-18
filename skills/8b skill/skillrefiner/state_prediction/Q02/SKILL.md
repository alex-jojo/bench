---
name: q02-next-state
description: Predict the complete state after one action.
---
# Transition rules

## K1 (Blue) rearrangement
- **BOTH_LEFT**: Move the left card to position 5 (e.g., Q02/H02 step 2: B89 from pos2→5). If both cards are already in positions 1-3 with left card at pos3, no change (Q02/H16 step 1).
- **BOTH_RIGHT**: Move both cards to positions 2 and 3 (e.g., Q02/H07 step 3: B cards from 4-5→3-4). If left card is at pos3, move to pos4 (Q02/H16 step 7).
- **SPLIT**: Move the left card to the right half (e.g., Q02/H12 step 1: B17 from pos3→4). If left card is at pos2, move to pos1 (Q02/H05 step 4).

## K2 (Green) rearrangement
- **BOTH_LEFT**: Move the right card to position 6 (e.g., Q02/H02 step 1: G78 from pos1→6). If both cards are in positions 1-3 with right card at pos3, no change (Q02/H13 step 4).
- **BOTH_RIGHT**: Swap both cards to front and back (e.g., Q02/H07 step 2: G cards from 4-5→1-5). If both cards are in positions 4-6, move left card to pos1 and right to pos6 (Q02/H18 step 3).
- **SPLIT**: Move the right card to position 3 (e.g., Q02/H15 step 2: G45 from pos4→3). If both cards are in positions 1-6 with right card at pos6, no change (Q02/H02 step 6).

## K3 (Red) rearrangement
- **BOTH_LEFT**: Swap both cards to front in reverse order (e.g., Q02/H03 step 1: R30 and R84→[R84, R30]). If left card is at pos2, move to pos1 (Q02/H19 step 2).
- **BOTH_RIGHT**: Move the left card to position 1 (e.g., Q02/H19 step 1: R18 from pos4→1). If both cards are in positions 5-6, move left card to pos1 and right to pos6 (Q02/H18 step 3).
- **SPLIT**: Move the right card to position 6 (e.g., Q02/H13 step 1: R30 from pos4→6). If right card is already at pos6, no change (Q02/H02 step 6).

## Key observations
- **Conflicts resolved**: K1 BOTH_LEFT moves left card to pos5 (Q02/H02) vs. no change (Q02/H16) → exception when left card is at pos3. K3 SPLIT moves right card to pos6 (Q02/H13) vs. no change (Q02/H02) → exception when right card is already at pos6.
- **Unresolved**: K1 BOTH_RIGHT rule conflicts between moving to pos2-3 (Q02/H07) and pos3-4 (Q02/H16). K2 BOTH_LEFT rule conflicts between moving right card to pos6 (Q02/H02) and no change (Q02/H13).

