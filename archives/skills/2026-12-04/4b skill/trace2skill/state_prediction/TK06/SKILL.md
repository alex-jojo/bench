---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
V1 affects tanks A/B, V2 affects B/C, V3 affects C/D. Only modify levels in the valve's designated tanks.

### Comparison Logic
Evaluate pre-action levels for assigned tanks:
- HIGH (left > right): Increase left, decrease right
- EQUAL (left = right): No change
- LOW (left < right): Decrease left, increase right

### Valve Effects
- V1: HIGH → A+1/B-1, EQUAL → no change, LOW → A-1/B+1
- V2: HIGH → B+1/C-1, EQUAL → no change, LOW → B-1/C+1
- V3: HIGH → C+1/D-1, EQUAL → no change, LOW → C-1/D+1

### Post-Action Validation
- Ensure no unintended changes to non-assigned tanks
- Confirm changes align with comparison outcome
- Set all levels to 0 if below zero

### Sequential Valve Application
Apply valves in this order: V2 → V3 → V1. This sequence ensures intermediate corrections don't disrupt final goals.

### Targeted Tank Correction
Prioritize valves affecting tanks not aligned with the goal state (e.g., adjust C/D with V3 if A/B are already correct).

### Validation & Documentation
1. After applying valve changes, validate all tanks are ≥0. If any tank <0, set to 0.
2. Document all tank comparisons (HIGH/EQUAL/LOW) before and after each valve operation.
3. Prioritize valves that directly improve target tanks when comparisons favor it (e.g., V2 when B > C to boost C).
