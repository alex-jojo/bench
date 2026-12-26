---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Valve Selection**: Choose V1 when A=B, V2 when B>C, V3 when C<D.
2. **Comparison Case**: For valve’s assigned tanks (V1: A/B, V2: B/C, V3: C/D), determine HIGH (left > right), EQUAL (equal), or LOW (left < right) using before state.
3. **Delta Rules**:
   - V1 (A/B): HIGH [-1,-1], EQUAL [0,0], LOW [1,0]
   - V2 (B/C): HIGH [0,-1], EQUAL [0,0], LOW [0,1]
   - V3 (C/D): HIGH [0,1], EQUAL [0,0], LOW [-1,0]
4. **Enforcement**:
   - Apply deltas only to assigned tanks
   - All deltas apply simultaneously
   - next_state[i] = max(0, before[i] + delta[i])
5. **Validation**:
   - Confirm comparison_case matches before-state tanks
   - Verify no cross-tank modifications
   - If after-state equals before-state, re-evaluate comparison_case and delta rules
6. **Dynamic Monitoring**: Check tank states post-update to adjust future actions if overshooting occurs.
