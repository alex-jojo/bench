---
name: q12-next-state
description: Predict the complete state after one action.
---
## Transition rules

### K1 (Blue)
- **BOTH_LEFT**: Move left B to position 2 (if in position 1) or 3 (if in 2-3), right B to 5. (H05, H17, H18, H13)
- **BOTH_RIGHT**: Move both B cards left by one position (e.g., 4-5 → 3-4). (H03, H12, H19)
- **SPLIT**: Move left B to position 2 (if in position 1) or 3 (if in 2-3), right B to 5. (H09, H13, H17)

### K2 (Green)
- **BOTH_LEFT**: Move both G cards to positions 2 and 6 (H19), or to front (positions 1-2) if both in left half (H07). (Conflicting H07 vs H19; prioritize H19)
- **BOTH_RIGHT**: Move left G to front (position 1) if both in right half (H09), or swap positions 1-4 (H13). (H09, H13)
- **SPLIT**: Move right G to position 3 if in right half (positions 4-6), or to position 6 if in left half (positions 1-3). (H07, H09, H13)

### K3 (Red)
- **BOTH_LEFT**: Swap positions 2-3 (H13), or shift right by one (positions 1-2 → 1-2, then 2-3). (H05, H18 vs H12; prioritize H05/H18)
- **BOTH_RIGHT**: Swap positions 1-6 (H12), or move left R to front (position 1) and right R to 6 (H20). (H12, H20)
- **SPLIT**: Move right R to end of right half (position 6) if in right half (positions 4-6), or to position 3 if in left half (positions 1-3). (H08, H11, H13; override H01 conflict)

## Unresolved cases
- K3 (Red) in SPLIT with left R in left half (positions 1-3): Movement inconsistent (H12 vs H01). 
- K2 (Green) in BOTH_LEFT with both in positions 1-2: Conflicting rules (H07 vs H19). 

## Key observations
- H05, H17, H18: K1 on SPLIT moves left B to 2/3, right B to 5.
- H19: K2 on BOTH_LEFT moves both G to 2/6.
- H12, H20: K3 on BOTH_RIGHT swaps 1-6 or moves left R to front.
- H08, H11: K3 on SPLIT moves right R to 6.
