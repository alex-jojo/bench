---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment
V1: A/B, V2: B/C, V3: C/D. Always apply deltas only to the valve's assigned tanks.

### Comparison Case Logic
For valve X, compare its assigned tanks (e.g., B/C for V2). Use HIGH if left > right, EQUAL if equal, LOW if left < right. Apply delta vectors based on this comparison.

### Delta Application
Apply delta changes only to the valve's assigned tanks. Do not modify other tanks. Use the same delta vector for all four tanks in [A,B,C,D] order.

### Valve Selection Strategy
When the comparison case indicates a need to adjust specific tanks, select the valve that directly addresses the target state's requirements. For example:
- Use V1 (A/B) when A > B (HIGH)
- Use V2 (B/C) when B > C (HIGH)
- Use V3 (C/D) when C > D (HIGH)
Always prioritize valves that align with the current state's proximity to the goal.

### Delta Application Steps
1. For the specified valve, compare the relevant tanks' levels (left vs right) to determine the comparison case (HIGH, EQUAL, or LOW)
2. Look up the delta vector from the rule table based on the valve and comparison case
3. Apply the delta vector to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i])
4. Clamp all tank values to zero or higher after updates

### Specific Delta Rules
For valve V2 in HIGH (B > C): apply delta [0, 0, -1, 0] to tanks B/C.

1. Identify valve's assigned tanks: V1 (A,B), V2 (B,C), V3 (C,D)
2. Compare assigned tanks: LEFT > RIGHT = HIGH, EQUAL, LEFT < RIGHT = LOW
3. Apply delta vector from rules[action][comparison_case] to only assigned tanks
4. Clamp all values to ≥ 0 after updates

### Delta Rules

| Valve | Comparison Case | Delta Vector [A, B, C, D] |
|------|------------------|--------------------------|
| V1   | LOW (A < B)      | [0, +1, 0, 0]            |
| V2   | HIGH (B > C)     | [0, 0, -1, 0]            |
| V3   | LOW (C < D)      | [0, 0, 0, 0]             |

Use this table to determine the exact delta vector for each valve and comparison case.
