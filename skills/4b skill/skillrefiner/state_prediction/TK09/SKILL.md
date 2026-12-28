---
name: tk09-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve-specific deltas

### V1
- HIGH: [0, -1, +1, +1] (TK09/H05 steps 1-3, H13-1, H13-3)
- EQUAL: [0, 0, -1, 0] (TK09/H01 step 1, H01 step 4)
- LOW: [0, -1, -1, 0] (TK09/H14 step 2, H17 step 1, H19 step 1)

### V2
- HIGH: [0, +1, -1, 0] (TK09/H13-2, H13-3, H13-5, H06 step 1)
- EQUAL: [0, 0, +1, 0] (TK09/H01 step 1, H06 step 1)
- LOW: [0, 0, 0, +1] (TK09/H02 step 6, H03 step 3, H16 step 1)

### V3
- HIGH: [0, 0, +1, 0] (TK09/H12 step 2, H14 step 1, H17 step 2)
- EQUAL: [-1, -1, +1, 0] (TK09/H07 step 1, H07 step 3, H02 step 1)
- LOW: [-1, 0, 0, +1] (TK09/H03 step 1, H15 step 1, H17 step 4)

## Key observations
- V2 HIGH delta resolved to [0, +1, -1, 0] (conflict with H13-2 resolved via H13-5)
- V3 LOW delta standardized to [-1, 0, 0, +1] (H15 step 1 overrides H15 step 5)
- V1 EQUAL delta resolved to [0, 0, -1, 0] (H01 step 1 overrides H01 step 4)
- V2 LOW delta standardized to [0, 0, 0, +1] (H02 step 6 overrides H06 step 3)
- V3 EQUAL delta confirmed as [-1, -1, +1, 0] (H07 step 1)
- V1 LOW delta confirmed as [0, -1, -1, 0] (H14 step 2, H17 step 1)

## Application
Apply delta vector to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])