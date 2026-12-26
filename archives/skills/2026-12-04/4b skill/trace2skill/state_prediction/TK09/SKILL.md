# Complete skill directory

## File SKILL.md

---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

### Single Valve Rule
Only the specified valve (in the task) may be opened once. Opening multiple valves is invalid and will result in failed transitions.

### Comparison Logic
1. For the opened valve, identify its assigned tanks (V1: A/B, V2: B/C, V3: C/D)
2. Compare left tank to right tank using:
   - HIGH if left > right
   - EQUAL if left == right
   - LOW if left < right
3. Apply valve effects based on comparison result (see valve specification)

### Valve Effects
- **V1 (A-B)**: If A < B, decrease B by 1; if A = B, no change; if A > B, increase A by 1.
- **V2 (B-C)**: If B > C, decrease B by 1; if B = C, no change; if B < C, increase C by 1.
- **V3 (C-D)**: If C > D, decrease D by 1; if C = D, no change; if C < D, increase C by 1.

### Validation
After each valve operation, validate that tank levels remain non-negative and match expected transition patterns. Clamp any negative levels to zero.

### Valve Selection
Choose the valve directly affecting target tanks (V1 for A/B, V2 for B/C, V3 for C/D). Only this valve opens and changes levels.

### Operation Order
Adjust tanks in sequence: lower tanks first (e.g., B/C), then higher tanks (e.g., D), finally target tanks (e.g., A/B). This ensures progressive goal alignment.

### Targeting Strategy
Prioritize valves affecting goal tanks (B for V2, D for V3). Use V3 first to adjust D, then V2 to refine B/C.

### Repetition Strategy
Repeat valve actions when comparisons remain favorable (e.g., reuse V1 when A > B persists).

### Reference: Exception Handling
[transition-rule-exceptions.md](transition-rule-exceptions.md) for edge cases where D is modified or other non-standard comparisons occur.


## File transition-rule-exceptions.md

---
name: transition-rule-exceptions
description: Edge cases for valve comparisons beyond standard rules.
---

## Exception Cases
- **V3 (C-D):** If D is modified, apply a secondary adjustment (e.g., C increases by 1 if D is lower).
- **EQUAL comparisons:** If both tanks are equal, the valve may have no effect or trigger a secondary rule (e.g., increase the left tank by 1 if the valve is V3).

