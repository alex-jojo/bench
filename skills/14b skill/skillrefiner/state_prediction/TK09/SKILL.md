---
name: tk09-next-state
description: Predict the complete state after one action.
---
## Transition rules

Each valve action applies a specific delta based on the comparison between its assigned tanks. Rules are derived from consistent observations across multiple traces. Unresolved cases are explicitly marked.

### Valve-specific rules

#### V1 (A-B)
- **LOW (A < B)**: [0,-1,-1,0] (supported by H01, H04, H06, H09, H12, H17)
- **HIGH (A > B)**: [0,-1,+1,+1] (supported by H02, H08, H10, H13)
- **EQUAL (A = B)**: Unresolved (no consistent delta observed)

#### V2 (B-C)
- **LOW (B < C)**: [0,0,0,+1] (supported by H01, H02, H06, H08, H19)
- **HIGH (B > C)**: [0,+1,-1,+1] (supported by H03, H04, H09, H13, H17)
- **EQUAL (B = C)**: [-1,0,+1,0] (supported by H01, H06, H07)

#### V3 (C-D)
- **LOW (C < D)**: [-1,0,0,+1] (supported by H01, H03, H04, H09, H10, H15, H17)
- **HIGH (C > D)**: [0,0,+1,0] (supported by H02, H08, H18)
- **EQUAL (C = D)**: [-1,-1,+1,0] (supported by H02, H07, H20)

### Application rules
1. Identify the specified valve (V1, V2, or V3).
2. Compare the relevant tanks (A-B for V1, B-C for V2, C-D for V3) in the `before` state.
3. Use the corresponding delta from the table above.
4. Apply all four deltas simultaneously: `next_state[i] = max(0, before[i] + delta[i])`.

### Key observations
- V1 LOW is consistently [0,-1,-1,0] across H01, H04, H06, H12, H17.
- V2 HIGH [0,+1,-1,+1] matches H03, H04, H09, H13.
- V3 LOW [-1,0,0,+1] is confirmed in H01, H03, H04, H09, H10, H15, H17.
- V3 EQUAL [-1,-1,+1,0] is supported by H02, H07, H20.
- Conflicts: V1 EQUAL (no evidence), V2 EQUAL (H01, H06, H07), V3 HIGH (H02, H08, H18).
