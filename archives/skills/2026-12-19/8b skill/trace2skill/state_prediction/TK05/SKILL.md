---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments & Scope
- **V1 affects A/B**, V2 affects B/C, V3 affects C/D. Only these tanks receive delta changes. Verify deltas target only assigned pairs (e.g., V1: A-B, V2: B-C, V3: C-D).

### Comparison Case Determination
1. For valve X, compare its assigned tanks (e.g., V1: A vs B). Use HIGH (left > right), EQUAL (left = right), or LOW (left < right).
2. Recalculate comparison_case using pre-action levels for each valve action.

### Delta Application
- Apply fixed delta vectors from `rules[action][comparison_case]` to **all four tanks** ([A, B, C, D]) simultaneously using `next_state[i] = max(0, before[i] + delta[i])`. Partial updates are invalid.
- Clamp values to ensure non-negative levels (e.g., zero if below).

### Validation & Prioritization
1. Confirm delta vector matches valve's assigned tanks (e.g., V1's LOW case uses [-1, +1, 0, 0]).
2. Prioritize valves affecting multiple tanks (V1 for A/B, V3 for C/D) or with largest level gaps.
3. Reuse valves in multiple comparison cases (e.g., V2 in EQUAL then LOW) for incremental adjustments.
4. Track valve usage counts to prevent multiple activations.

### Goal Alignment
Track tanks furthest from targets. Prioritize valves that directly address unmet goals to maximize budget efficiency.
