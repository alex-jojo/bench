---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1** affects A and B
- **V2** affects B and C
- **V3** affects C and D

### Delta Rules
- **V1 (A/B):** EQUAL (A=B): A-1, B-0, C-0, D-0; LOW (A<B): A-1, B-0, C+1, D-0
- **V2 (B/C):** EQUAL (B=C): B-1, C-0, D-0, A-0; LOW (B<C): B-1, C+1, D-0, A-0
- **V3 (C/D):** EQUAL (C=D): C-1, D-0, A-0, B-0; LOW (C<D): C-1, D+1, A-0, B-0

### Workflow Steps
1. Compare assigned tanks (e.g., A/B for V1) to determine HIGH/EQUAL/LOW
2. Fetch delta vector from rules[action][comparison_case] for all four tanks [A, B, C, D]
3. Apply changes via next_state[i] = max(0, before[i] + delta[i])
4. Verify all tanks (A-D) for unintended side effects

### Prioritization
- Address HIGH discrepancies first (e.g., C>D for V3 yields [0,0,0,0] delta)
- Repeat valves in same comparison case for controlled adjustments
- Alternate valves (V1 → V3 → V2 → V3) for balanced corrections

### Budget Strategy
Reserve steps for critical adjustments. Prioritize valves connecting tanks with large discrepancies before exhausting available steps.
