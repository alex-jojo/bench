---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment Check
Valves only affect their assigned tank pairs:
- V1: A & B
- V2: B & C
- V3: C & D
Always verify the valve's assigned tanks before applying effects. Do not modify tanks outside this pair.

### Comparison-Based Effect Application
When a valve is opened:
1. Compare the two connected tanks (A-B, B-C, or C-D)
2. Apply valve's fixed four-tank change based on comparison:
   - HIGH (left > right): Add 1 to left, subtract 1 from right
   - EQUAL (left = right): No changes
   - LOW (left < right): Subtract 1 from left, add 1 to right

### Validation Check
After applying effects, ensure all tank levels are non-negative. For example: V2 decreases C by 1 and increases B by 1 when B < C (LOW).

### Valve Application Rules
1. Only modify tanks explicitly assigned to the valve (V1: A/B, V2: B/C, V3: C/D)
2. When opening a valve, first compare the two assigned tanks:
   - HIGH: apply +1 to left tank, -1 to right
   - EQUAL: apply 0 to both
   - LOW: apply -1 to left, +1 to right
3. After applying effects, clamp all tank values to ≥0

### Valve Comparison Consistency
Valve effects must be deterministic: same comparison type and assigned tanks must produce identical four-tank changes. Verify consistency across all transitions.

### Tank-Specific Valve Assignment
V1: A/B, V2: B/C, V3: C/D. Only assigned tanks may change. Non-assigned tank changes (e.g., A during V2) are invalid and indicate rule misapplication.

### Validation Checklist
1. Confirm valve affects only assigned tanks
2. Verify same comparison type produces same changes
3. Check no non-assigned tank changes
4. Ensure all transitions align with recorded examples

### Sequential Application
Apply valves in order: V1 → V2 → V3 to ensure coordinated adjustments

### Fixed Change Lookup
Use pre-defined changes based on comparison:
- HIGH: Add 1 to left, subtract 1 from right
- EQUAL: No change
- LOW: Subtract 1 from left, add 1 to right

### Non-local Interactions
Changes to one tank may indirectly affect others (e.g., B is influenced by V1 and V2). Validate all four tanks after each valve operation.
