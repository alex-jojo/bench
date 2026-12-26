---
name: q03-next-state
description: Predict the complete state after one action.
---
## Transition rules
### Supported Rules
- **K1 (G)**
  - **SPLIT**: Swap positions 1 and 3 (H04, H08, H11, H19)
  - **BOTH_RIGHT**: Use source positions [1,3,4,5,6,2] (H03 Step 2)
  - **BOTH_LEFT**: Unresolved (H06 Step 3 vs H09 Step 1)
- **K2 (R)**
  - **BOTH_LEFT**: Move position 6 to front, shift others left (H03 Step 4)
  - **BOTH_RIGHT**: Unresolved (H13 Step 1 vs H14 Step 1)
  - **SPLIT**: Conflicting (H12-5 vs H16-1/2)
- **K3 (B)**
  - **BOTH_LEFT**: Swap positions 3 and 5 (H03 Step 1, H08 Step 1)
  - **BOTH_RIGHT**: Swap positions 2 and 4 (H08 Step 5, H20 Step 3)
  - **SPLIT**: Conflicting (H18 Steps 1-4 vs H19 Steps 2-3)
### Unresolved Branches
- K1 (G) BOTH_LEFT/BOTH_RIGHT
- K2 (R) BOTH_RIGHT/SPLIT
- K3 (B) SPLIT
### Key Observations
- Conflicts: K2 (R) SPLIT (H12-5 vs H16-1/2), K3 (B) SPLIT (H18 Steps 1-4 vs H19 Steps 2-3)
- Supported: K1 (G) SPLIT (H04, H08, H11, H19), K3 (B) BOTH_RIGHT (H08 Step 5, H20 Step 3)
