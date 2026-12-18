---
name: tk04-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A-B)
- **HIGH (A > B)**: Delta [1, 0, -1, 1] (confirmed by H03, H08, H18) - A↑1, B→, C↓1, D↑1
- **EQUAL (A = B)**: Delta [-1, 0, 0, 0] (confirmed by H05, H10) - A↓1, B→, C→, D→
- **LOW (A < B)**: Delta [0, +1, 0, 0] (confirmed by H10, H12) - A→, B↑1, C→, D→

## Valve V2 (B-C)
- **HIGH (B > C)**: Delta [0, -1, +1, 0] (confirmed by H04, H07) - A→, B↓1, C↑1, D→
- **EQUAL (B = C)**: Delta [0, +1, +1, 0] (confirmed by H04, H10) - A→, B↑1, C↑1, D→
- **LOW (B < C)**: Delta [0, 0, 0, +1] (confirmed by H04, H06) - A→, B→, C→, D↑1

## Valve V3 (C-D)
- **HIGH (C > D)**: Delta [0, -1, 0, +1] (confirmed by H01, H05) - A→, B↓1, C→, D↑1
- **EQUAL (C = D)**: Delta [0, 0, 0, +1] (confirmed by H01, H05) - A→, B→, C→, D↑1
- **LOW (C < D)**: Delta [1, 0, +1, -1] (confirmed by H01, H08) - A↑1, B→, C↑1, D↓1

## Application rules
- All deltas apply **simultaneously** to [A, B, C, D] tanks.
- After applying deltas, set any tank level below 0 to 0.
- Only the specified valve opens **once**; others remain inactive.

## Key observations
- V2-HIGH delta resolved to [0,-1,+1,0] (H04, H07) over conflicting [1,-1,1,0] (H03).
- V1-HIGH delta confirmed as [1,0,-1,1] (H03, H08) over [1,0,0,0] (H02).
- V3-HIGH delta confirmed as [0,-1,0,+1] (H01, H05) over [0,0,0,+1] (H06).
- V3-LOW delta [1,0,+1,-1] (H01, H08) consistently applies.

