---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Valve Assignments**: V1 → A/B, V2 → B/C, V3 → C/D. Only assigned tanks are modified.
2. **Comparison Case**: For valve X, compare left and right tanks (e.g., B/C for V2) to select HIGH (left > right), EQUAL (left = right), or LOW (left < right).
3. **Delta Rules**: 
   - V1 (A,B): LOW → [-1, 0, +1, 0], EQUAL → [0, 0, 0, 0], HIGH → [+1, 0, -1, 0]
   - V2 (B,C): LOW → [0, -1, 0, +1], EQUAL → [0, 0, 0, 0], HIGH → [0, +1, 0, -1]
   - V3 (C,D): LOW → [0, +1, -1, 0], EQUAL → [0, 0, 0, 0], HIGH → [0, -1, +1, 0]
4. **Application**: Apply all deltas simultaneously. Clamp negative values to zero: next_state[i] = max(0, before[i] + delta[i])
