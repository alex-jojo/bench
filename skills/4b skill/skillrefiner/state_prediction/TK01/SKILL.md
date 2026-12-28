---
name: tk01-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Valve V1 (A/B)
- **EQUAL (A == B)**: delta [0, +1, 0, 0] (B increases by 1)
- **LOW (A < B)**: delta [-1, +1, 0, 0] (A decreases by 1, B increases by 1)
- **HIGH (A > B)**: delta [1, 0, 1, 0] (A increases by 1, C increases by 1)

## Valve V2 (B/C)
- **EQUAL (B == C)**: delta [0, 0, +1, 0] (C increases by 1)
- **LOW (B < C)**: delta [0, -1, +1, 0] (B decreases by 1, C increases by 1)
- **HIGH (B > C)**: delta [0, +1, 0, +1] (B increases by 1, D increases by 1)

## Valve V3 (C/D)
- **EQUAL (C == D)**: delta [0, 0, 0, +1] (D increases by 1)
- **LOW (C < D)**: delta [0, 0, -1, +1] (C decreases by 1, D increases by 1)
- **HIGH (C > D)**: delta [1, 0, 1, 0] (A increases by 1, C increases by 1)

## Application Rules
1. Apply delta to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])
2. Resolve conflicts by prioritizing majority-supported rules (e.g., V3 HIGH delta [1,0,1,0] from TK01/H02)
3. Disregard outlier traces (e.g., TK01/H13's V3 LOW delta [-1,0,-1,1] is invalid due to valve assignment)

# Key Observations
- **TK01/H02**: V3 HIGH delta [1,0,1,0] (A/C increase) confirmed as correct despite valve assignment
- **TK01/H13**: V3 LOW delta [-1,0,-1,1] invalid (C/D only); resolved to [0,0,-1,1]
- **TK01/H17**: V1 HIGH delta [1,0,0,0] invalid (C not affected); resolved to [1,0,1,0] for V3 HIGH
- **TK01/H15**: V2 LOW delta [0,-1,1,0] consistent across multiple traces

confidence:0.95