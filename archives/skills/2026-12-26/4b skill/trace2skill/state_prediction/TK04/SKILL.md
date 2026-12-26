---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Identify the specified valve** (V1: A/B, V2: B/C, V3: C/D)
2. **Compare assigned tanks** for the valve: HIGH if left > right, EQUAL if same, LOW if left < right
3. **Look up delta vector** from rules[action][comparison_case] (e.g., V2 with B < C → [0,0,0,+1])
4. **Apply deltas** to only the two assigned tanks: next_state[i] = max(0, before[i] + delta[i])

### Critical Checks
- **Do not** modify tanks outside the valve's assigned pair (e.g., V2 affects B/C only)
- **Always** compare the correct tank pair for each valve (e.g., V2 must compare B vs C, not C vs D)

### Example: V2 (B/C) with B < C (LOW) → delta [0,0,0,+1] for D

### Valve Application Sequence
Apply valves in order: V1 (A/B), then V2 (B/C), then V3 (C/D). Each valve's effect must be applied sequentially, with intermediate states preserved.

### Delta Validation
If delta affects unassigned tanks, this is a critical error. Recheck rules for the specified valve and comparison case.
