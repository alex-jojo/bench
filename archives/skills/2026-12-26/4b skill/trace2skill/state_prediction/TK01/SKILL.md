---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Delta Enforcement
- Only tanks assigned to the valve may be modified
- Delta vector must match valve's assigned tanks (e.g., V1 affects [A,B], V2 affects [B,C], V3 affects [C,D])

### Comparison Case Logic
- For valve X, compare assigned tanks (e.g., B/C for V2)
- Use HIGH/EQUAL/LOW to select delta vector from rules
- Delta applies only to assigned tanks

### Delta Application Rules
1. Identify valve's assigned tanks
2. Apply delta vector only to those tanks
3. Leave other tanks unchanged

### Comparison Case Validation
For valve Vx:
- Compare the two assigned tanks (e.g., B/C for V2)
- Use the comparison case (HIGH/EQUAL/LOW) between these two tanks
- This determines the delta vector for the valve

1. Identify the specified valve (V1/V2/V3) based on current state and goal
2. Compare assigned tanks (A/B for V1, B/C for V2, C/D for V3) to determine comparison case (HIGH/EQUAL/LOW)
3. Apply delta vector uniformly to all four tanks using rules[action][comparison_case]
4. Clamp all tank values to zero or higher

### Valve Sequence
Apply valves in sequence: V3 → V2 → V1 (repeat as needed)

### Comparison Case Guide
- HIGH: Left tank > right tank
- EQUAL: Tanks match
- LOW: Left tank < right tank

### Delta Vector Application
Apply changes simultaneously to all tanks using the same delta value for each coordinate

### Validation Check
After applying the delta vector:
- Ensure all tank levels are non-negative.
- Confirm the delta vector matches the recorded before/after states for the comparison case.
