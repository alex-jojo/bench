---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
V1: A/B
V2: B/C
V3: C/D

### Comparison Logic
For valve Vx, compare the left tank (A/B/C) with the right tank (B/C/D) in the before state. Use HIGH, EQUAL, or LOW based on values.

### Key Rule
Only modify tanks assigned to the active valve. Never alter tanks outside its pair.

Ensure each valve is opened exactly once. Track used valves and reject repeated openings. If a valve is already active, do not apply its delta.

Define delta vectors for each valve and comparison case:

- **V1 (A-B)**: HIGH (A>B) → [0, -1, 0, 0]; EQUAL (A=B) → [1, 0, 0, 0]
- **V2 (B-C)**: HIGH (B>C) → [0, -1, 0, 0]; EQUAL (B=C) → [0, 0, 0, 0]
- **V3 (C-D)**: HIGH (C>D) → [0, 0, -1, 0]; EQUAL (C=D) → [0, 0, 0, 0]

**Consistency Check**: Before applying a valve, verify the delta vector matches the predefined rules for the current comparison case.

### Delta Application Rules

1. For valve V1 (A/B): 
   - HIGH (A > B): delta [0, -1, 0, 0]
   - EQUAL (A = B): delta [1, 0, 0, 0]
   - LOW (A < B): delta [-1, 0, 0, 0]

2. For valve V2 (B/C): 
   - HIGH (B > C): delta [0, -1, 0, 0]
   - EQUAL (B = C): delta [0, 0, 0, 0]
   - LOW (B < C): delta [0, -1, 0, 0]

3. For valve V3 (C/D): 
   - HIGH (C > D): delta [0, 0, -1, 0]
   - EQUAL (C = D): delta [0, 0, 0, 0]
   - LOW (C < D): delta [0, 0, -1, 0]

✅ Always apply deltas to only the valve's assigned tanks (e.g., V1 affects A/B only)

### Verification Checklist
- Confirm comparison_case is between the valve's assigned tanks
- Apply delta vector only to the valve's assigned tanks
- Ensure delta vector matches the rule table for the comparison_case
- Validate all four tanks are updated simultaneously with max(0, before + delta)
