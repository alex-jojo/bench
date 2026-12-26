---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Activation & Comparison Validation
1. Confirm the specified valve is opened exactly once; no other valves activate in the same step.
2. For valve V1 (A-B), compare A and B; for V2 (B-C), compare B and C; for V3 (C-D), compare C and D.
3. Use **only** the original [A, B, C, D] before-state values for comparison cases (HIGH/EQUAL/LOW).

### Delta Scope & Application
- **V1 (A/B)**: Affects only tanks A and B
- **V2 (B/C)**: Affects only tanks B and C
- **V3 (C/D)**: Affects only tanks C and D

Apply delta vectors **only to the valve's assigned tanks** (e.g., V1: A/B, V2: B/C, V3: C/D). Use pre-defined rules:
   - V1 (A-B): [-1, +1, 0, 0] for HIGH (A>B), [0, 0, 0, 0] for EQUAL, [+1, -1, 0, 0] for LOW
   - V2 (B-C): [0, -1, +1, 0] for HIGH (B>C), [0, 0, 0, 0] for EQUAL, [0, +1, -1, 0] for LOW
   - V3 (C-D): [0, 0, -1, +1] for HIGH (C>D), [0, 0, 0, 0] for EQUAL, [0, 0, +1, -1] for LOW

Apply deltas **simultaneously to all four tanks** ([A, B, C, D]) and clamp values to minimum 0. Prioritize valves controlling goal tanks (e.g., use V3 for tank D).

### Critical Validation
1. Isolate valve-connected tanks: Never modify tanks not directly linked to the activated valve.
2. Block external deltas: Ensure delta vectors strictly affect only the valve's assigned tanks.
3. Recheck comparison cases for all valves after delta application to ensure correct subsequent operations.

**Example**: V1 opened with A<B (3,4,9,11) → [2,4,10,11] using [+1, -1, 0, 0]
