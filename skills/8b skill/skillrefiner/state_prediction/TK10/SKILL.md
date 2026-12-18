---
name: tk10-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve delta rules

### V1 (A-B)
- **HIGH** (A > B): [1, 0, -1, 1] (confirmed by H01, H04, H13, H19, H20)
- **LOW** (A < B): [0, -1, 0, 1] (confirmed by H03, H06, H11, H17, H18, H19, H20)
- **EQUAL** (A = B): unresolved (conflicting deltas in H03, H12, H18)

### V2 (B-C)
- **HIGH** (B > C): [1, -1, 0, -1] (confirmed by H01, H04, H06, H09, H13, H14, H16, H17, H18, H19, H20)
- **LOW** (B < C): [0, 0, 0, 1] (confirmed by H03, H07, H11, H17, H18, H20)
- **EQUAL** (B = C): unresolved (conflicting deltas in H02, H08, H12, H18)

### V3 (C-D)
- **HIGH** (C > D): [0, 1, -1, 0] (confirmed by H01, H04, H06, H09, H13, H14, H16, H17, H19)
- **LOW** (C < D): [0, 0, 0, -1] (confirmed by H01, H03, H06, H11, H13, H17, H18, H19, H20)
- **EQUAL** (C = D): [1, 1, 0, -1] (confirmed by H01, H04, H08, H12, H14)

## Application rules
1. Compare tanks for the valve's assigned pairs (V1: A-B, V2: B-C, V3: C-D)
2. Apply delta vector for the valve and comparison case
3. Clamp all values to ≥0 simultaneously
4. Unresolved cases (EQUAL for V1/V2) use fallback: no change for tanks not directly connected

## Key observations
- V2's EQUAL case conflicts: H02/H08 show [0,-1,0,+1] vs H18 shows [0,-1,0,0]
- V1's EQUAL case lacks consistent evidence (H03: [0,+1,0,0], H12: [0,+1,0,0], H18: [0,+1,0,-1])
- V2's HIGH case consistently reduces D (H05: D↓1, H09: D↓1, H16: D↓1)
- V3's LOW case always reduces D (H03: D↓1, H11: D↓1, H17: D↓1)
- V1's HIGH case increases A and D while reducing C (H01: A↑1, D↑1, C↓1, H19: A↑1, D↑1, C↓1)

