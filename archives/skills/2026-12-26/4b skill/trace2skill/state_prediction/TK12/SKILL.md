---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Tank Associations
V1: A and B
V2: B and C
V3: C and D

### Comparison Case Determination
For valve Vx, compare the before state of its assigned tanks (e.g., V1 compares A and B). Use HIGH, EQUAL, or LOW based on left > right, left == right, or left < right.

### Delta Application
1. Identify the specified valve (V1/V2/V3)
2. Determine comparison_case from [A,B], [B,C], [C,D] using HIGH/EQUAL/LOW
3. Lookup delta from rule table: rules[action][comparison_case]
4. Apply delta to all four tanks: [A,B,C,D] = [max(0, before[i]+delta[i]) for i in 0-3]
5. Ensure deltas are consistent across transitions

DO NOT: apply deltas based on current state values. Use fixed rule table entries for each valve and comparison case.

1. **Valve Activation**: Confirm the specified valve is opened exactly once. Do not repeat valve activations.
2. **Valve Scope**: Apply delta changes only to tanks assigned to the valve (V1: A/B, V2: B/C, V3: C/D).
3. **Comparison Case**: For the valve's assigned tanks, compare left vs right levels (HIGH if left > right, EQUAL if equal, LOW if left < right).
4. **Delta Lookup**: Use rules[action][comparison_case] to get the delta vector.
5. **Simultaneous Update**: Apply delta to assigned tanks: next_state[i] = max(0, before[i] + delta[i])
6. **Validation**: Ensure no valve is used more than once and all tank values are non-negative.

1. Identify the specified valve (V1, V2, or V3).
2. Determine comparison_case by comparing the assigned tanks of the valve:
   - V1: A vs B (HIGH if A > B, EQUAL if A = B, LOW if A < B)
   - V2: B vs C
   - V3: C vs D
3. Look up delta vector for valve and comparison_case from fixed rules.
4. Apply delta to all four tanks: [A, B, C, D] = [max(0, before[A]+delta[A]), ...].
5. Delta vectors are consistent for same valve and comparison_case. Example: V1 LOW always decreases A by 1 and increases C by 1.

Note: Delta direction depends on comparison_case (e.g., LOW → target tank increases). Always clamp values to zero after application.
