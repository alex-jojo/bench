---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments & Comparison Cases
- **Valve Effects**: V1 (A/B), V2 (B/C), V3 (C/D) affect only their connected tanks. Comparison_case is determined by pre-action state of assigned tanks:
  - HIGH: Left > Right (e.g., A > B for V1)
  - EQUAL: Left == Right
  - LOW: Left < Right

### Valve Behavior by Comparison Case

**V1 (A & B):**
- HIGH: [A:+1, B:0, C:0, D:0]
- EQUAL: [A:+1, B:-1, C:0, D:0]
- LOW: [A:0, B:-1, C:0, D:0]

**V2 (B & C):**
- HIGH: [A:0, B:+1, C:0, D:0]
- EQUAL: [A:0, B:+1, C:-1, D:0]
- LOW: [A:0, B:0, C:-1, D:0]

**V3 (C & D):**
- HIGH: [A:0, B:0, C:+1, D:0]
- EQUAL: [A:0, B:0, C:+1, D:-1]
- LOW: [A:0, B:0, C:0, D:-1]

### Delta Application Rules
1. Apply fixed delta vectors to **all four tanks** simultaneously ([A, B, C, D] order). Unconnected tanks receive 0 delta.
2. Use `rules[action][comparison_case]` to retrieve deltas. Apply `max(0, before[i] + delta[i])` to ensure non-negative values.
3. **EQUAL Comparisons**: Deltas affect both connected tanks symmetrically (e.g., +1/-1 for V1 in EQUAL case).
4. **LOW/HIGH Comparisons**: Follow valve-specific delta patterns but apply deltas simultaneously.

### Step-by-step Process
1. Identify valve and its connected tanks.
2. Determine comparison_case using pre-action state.
3. Retrieve delta vector from rule table.
4. Apply deltas to all tanks simultaneously with clamping.
5. Validate results: Confirm comparison_case matches original state and all tanks ≥ 0.

### Strategic Prioritization
- **Balance first**: Prioritize equalizing tanks (e.g., C/D for V3) to simplify delta application.
- **High-impact valves**: Target valves connecting tanks with largest discrepancies first.
- **Budget efficiency**: Use no-op deltas ([0,0,0,0]) when possible to avoid wasting budget.
- **Sequential adjustments**: Repeated valve use can incrementally adjust states when deltas align with goals.

### Best Practices
- Apply deltas in sequence (A→B→C→D) for systematic balancing.
- Always clamp values to 0 to prevent negative levels.
- Track intermediate states after each valve operation to prevent overshooting target levels.
