---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Valve Assignments**: V1 affects A/B, V2 affects B/C, V3 affects C/D. Only these tanks may change.
2. **Comparison Check**: Before applying a valve, compare its assigned tanks (e.g., A/B for V1). Use HIGH (left > right), EQUAL (left = right), or LOW (left < right) to determine effect.
3. **Fixed Effects**: Each comparison (HIGH, EQUAL, LOW) has fixed tank changes for the valve's assigned tanks. Do not assume effects change based on tank values.
4. **No Cross-Valve Effects**: Never modify tanks outside the valve's assigned pair (e.g., D when using V2).

### Valve Effect Rules

For each valve, determine its effect based on the comparison of its assigned tanks:
- **V1 (A/B)**: If A < B → A+1, B+1; if A > B → A-1, B-1; if equal → no change.
- **V2 (B/C)**: If B < C → B+1, C+1; if B > C → B-1, C-1; if equal → no change.
- **V3 (C/D)**: If C < D → C+1, D-1; if C > D → C-1, D+1; if equal → no change.

Always check the comparison before applying the valve's effect.

### Valve Sequencing
Use V1 → V3 → V2 cycle for systematic adjustments. Prioritize valves directly affecting target tanks (e.g., V3 for C/D). Apply valves in repeating 3-step cycles for iterative refinement.

### Target Prioritization
Focus on valves linked to critical tanks first. For C/D, use V3 repeatedly to build levels incrementally.

### Budget/Goal Check
- Use valve exactly once
- Align valve effect with goal state (if possible)
- If multiple steps needed, prioritize goal alignment over budget

### Single Valve Enforcement
Ensure only the specified valve is opened exactly once. Check the valve's effect on the target tanks to ensure alignment with the goal.
