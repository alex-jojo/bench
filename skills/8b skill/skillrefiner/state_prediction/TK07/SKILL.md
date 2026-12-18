---
name: tk07-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve action deltas

### V1 (A and B)
- **HIGH** (A > B): [0, -1, +1, 0] (H01, H04, H06, H09, H10)
- **EQUAL** (A = B): [+1, +1, 0, -1] (H01, H05)
- **LOW** (A < B): [0, -1, 0, 0] (H01, H04, H06, H09, H07, H10)

### V2 (B and C)
- **HIGH** (B > C): [0, 0, -1, 0] (H01, H04, H07, H09, H10)
- **EQUAL** (B = C): [-1, 0, 0, +1] (H01, H04, H06, H09, H10)
- **LOW** (B < C): [-1, +1, -1, 0] (H01, H04, H07, H09, H10)

### V3 (C and D)
- **HIGH** (C > D): [+1, -1, +1, 0] (H01, H04, H09, H10)
- **EQUAL** (C = D): [0, +1, +1, 0] (H01, H04, H09, H10)
- **LOW** (C < D): [0, -1, 0, 0] (H01, H04, H06, H09, H10)

## Procedure
1. **Identify the action valve** (V1/V2/V3). 
2. **Compare connected tanks**: 
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
   - Use HIGH, EQUAL, or LOW based on relative values.
3. **Apply delta vector** from the table above to all four tanks: 
   - next_state[i] = max(0, before[i] + delta[i])

## Key observations
- **Confirmed deltas**: All comparison cases have consistent deltas across traces (H01, H04, H06, H07, H09, H10). 
- **Unresolved cases**: None; all valve-comparison cases are fully resolved.
