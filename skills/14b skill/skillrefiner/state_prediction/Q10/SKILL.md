---
name: q10-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Key-specific rearrangement rules
#### K1 (Green)
- **BOTH_LEFT**: Rearranges queue as [6,1,2,3,4,5] (H03 step 2, H20 step1). Overrides conflicting H17 step5 data.
- **BOTH_RIGHT**: 
  - If G cards are in positions 5-6: shift left by one (H05 step2).
  - If G cards are in positions 4-6: swap positions 4 and 6 (H06 step3).
  - Conflict: H05/H06 show position-dependent behavior.
- **SPLIT**: Swaps positions 1 and 3 (H04 step2, H19 step3, H20 step2). Conflicts with H05 step2 (shift left) but supported by 3+ traces.

#### K2 (Blue)
- **BOTH_LEFT**: Swaps positions 3 and 5 (H04 step1, H18 step2). Confirmed by H04/H18.
- **BOTH_RIGHT**: Moves first blue card in right half (positions 4-6) to front (H02 step1, H07 step1). Confirmed by H02/H07.
- **SPLIT**: 
  - If left B is in position 2 and right B in position 6: move left B to 2 and right B to 5 (H01 step1, H13 step5).
  - If left B is in position 2 and right B in position 4: move left B to 6 and right B to 3 (H14 step4).
  - Conflict: H01 step5 shows left B (pos2) → 6 and right B (pos4) → 3, contradicting earlier patterns.

#### K3 (Red)
- **BOTH_LEFT**: 
  - If R cards are in positions 1-3: move first R to end and second R to position 2 (H10 step2, H01 step3).
  - If R cards are in positions 2-3: move second R to position 6 (H03 step5).
- **BOTH_RIGHT**: Swaps positions 2 and 6 (H06 step1, H12 step3). Confirmed by H06/H12.
- **SPLIT**: 
  - If R cards are in positions 1-4: swap left R to position 2 and right R to position 5 (H14 step1).
  - If R cards are in positions 3-4: move left R to position 4 and right R to position 5 (H16 step2, H19 step6).
  - Conflict: H03 step3 shows R card in position 5 → position 2 without changing others.

### Key observations
- K2 (B) SPLIT behavior depends on initial positions (H01 step1 vs H01 step5 vs H14 step4).
- K1 (G) BOTH_RIGHT has position-dependent behavior (H05 step2 vs H06 step3).
- K3 (R) SPLIT rules are inconsistent (H14 step1 vs H03 step3).
- K2 (B) BOTH_RIGHT consistently moves first blue in right half to front (H02/H07).
- K1 (G) SPLIT is well-supported (H04/H19/H20) despite H05 step2 anomaly.
