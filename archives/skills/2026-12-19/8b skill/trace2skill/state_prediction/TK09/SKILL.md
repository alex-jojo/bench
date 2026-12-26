# Complete skill directory

## File SKILL.md

---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments
- V1 controls A/B, V2 controls B/C, V3 controls C/D

### Comparison Case Rules
1. For valve Vx, compare its assigned tanks (e.g., B vs C for V2)
2. Use HIGH (left > right), EQUAL (left == right), or LOW (left < right)

### Structured Workflow
1. **Identify valve** and its connected tanks (V1: A/B, V2: B/C, V3: C/D)
2. **Determine comparison_case** using before-state levels
3. **Apply delta vector** from rules[action][comparison_case] to all four tanks simultaneously
4. **Clamp values** to ≥0 using next_state[i] = max(0, before[i] + delta[i])
5. **Validate** changes match expected patterns

### Delta Application Details
- Valves affect all four tanks via fixed delta vectors (e.g., V2-HIGH: [0,1,-1,0])
- Single-use valves: Each action opens only one valve exactly once

### Example
V2 opens when B > C (HIGH): apply [0,1,-1,0] to [A,B,C,D], clamping values ≥0

### Reference
See [transition-rule-evidence.md](references/transition-rule-evidence.md) for delta tables and analysis patterns.


## New Section

## Reference: Transition Rule Evidence
See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed delta vector tables and case analysis patterns.

## File references/transition-rule-evidence.md

## Delta Vector Tables

### V1 (A/B)
- HIGH (A > B): [1, -1, 0, 0]
- EQUAL (A = B): [0, 0, 0, 0]
- LOW (A < B): [-1, 1, 0, 0]

### V2 (B/C)
- HIGH (B > C): [0, 1, -1, 0]
- EQUAL (B = C): [0, 0, 0, 0]
- LOW (B < C): [0, -1, 1, 0]

### V3 (C/D)
- HIGH (C > D): [0, 0, 1, -1]
- EQUAL (C = D): [0, 0, 0, 0]
- LOW (C < D): [0, 0, -1, 1]

## Analysis Patterns
- Use HIGH/LOW comparisons for incremental adjustments
- Prioritize valves that directly affect target tanks

