# Complete skill directory

## File SKILL.md

---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment & Comparison
- **V1 (A/B)**: Compare A vs B; affects all four tanks via delta vector
- **V2 (B/C)**: Compare B vs C; affects all four tanks via delta vector
- **V3 (C/D)**: Compare C vs D; affects all four tanks via delta vector

### Structured Workflow
1. **Identify valve** and its assigned tanks (e.g., V1 = A/B)
2. **Determine comparison_case**: HIGH (left > right), EQUAL (match), or LOW (left < right)
3. **Select delta vector**: Use `rules[action][comparison_case]` for fixed four-tank changes
4. **Simultaneous update**: Apply delta to all four tanks [A, B, C, D] using `next_state[i] = max(0, before[i] + delta[i])`
5. **Validate**: Confirm all four tanks match expected states; skip valve if no net impact

### Critical Rules
- Deltas apply uniformly to all tanks, even if valve connects to two
- Reuse valves in changing comparison cases for iterative adjustments
- Always verify comparison_case before applying changes
- Clamp values to ≥0 using `max(0, ...)`

### Validation Checklist
- Confirm valve's connected tanks match comparison_case
- Ensure deltas are applied uniformly across all four tanks
- Verify zero clamping after updates
- Skip valves with zero net impact

### Reference
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for full delta vector mappings


**Warning**: Avoid oscillation - repeated valve openings on same tanks waste budget. Prioritize actions that directly reduce tank discrepancies. Always apply full delta vectors simultaneously.


## File references/transition-rule-evidence.md

## Valve Delta Vectors
V1:
- HIGH: [0, +1, -1, 0]
- EQUAL: [0, 0, 0, 0]
- LOW: [0, -1, +1, 0]

V2:
- HIGH: [+1, 0, -1, 0]
- EQUAL: [0, 0, 0, 0]
- LOW: [-1, 0, +1, 0]

V3:
- HIGH: [0, 0, -1, +1]
- EQUAL: [0, 0, 0, 0]
- LOW: [0, 0, +1, -1]

