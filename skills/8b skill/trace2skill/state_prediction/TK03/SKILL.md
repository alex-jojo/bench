# Complete skill directory

## File SKILL.md

---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Step-by-step Process
1. Identify the specified valve (V1/V2/V3)
2. Compare assigned tanks: 
   - V1 (A-B), V2 (B-C), V3 (C-D)
   - HIGH if left > right, EQUAL if equal, LOW if left < right
3. Apply delta from rules[action][comparison_case] to all four tanks simultaneously
4. Clamp values to ≥0

### Valve Effects

- **V1 (A/B)**:
  - HIGH (A > B): [0, +1, 0, 0]
  - EQUAL (A = B): [0, 0, 0, 0]
  - LOW (A < B): [0, -1, 0, 0]

- **V2 (B/C)**:
  - HIGH (B > C): [0, 0, -1, +1]
  - EQUAL (B = C): [-1, 0, -1, 0]
  - LOW (B < C): [0, 0, +1, 0]

- **V3 (C/D)**:
  - HIGH (C > D): [0, 0, -1, +1]
  - EQUAL (C = D): [-1, 0, -1, 0]
  - LOW (C < D): [0, 0, +1, 0]

### Valve Delta Rules

| Valve | Comparison Case | Delta Vector [A, B, C, D] |
|-------|----------------|--------------------------|
| V1    | HIGH (A>B)     | [0, +1, 0, 0]            |
| V1    | EQUAL (A=B)    | [0, 0, 0, 0]            |
| V1    | LOW (A<B)      | [0, -1, 0, 0]           |
| V2    | HIGH (B>C)     | [0, 0, -1, +1]          |
| V2    | EQUAL (B=C)    | [-1, 0, -1, 0]          |
| V2    | LOW (B<C)      | [0, 0, +1, 0]           |
| V3    | HIGH (C>D)     | [0, 0, -1, +1]          |
| V3    | EQUAL (C=D)    | [-1, 0, -1, 0]          |
| V3    | LOW (C<D)      | [0, 0, +1, 0]           |

**Procedure**: 1. Identify the valve. 2. Compare tank pairs (A-B for V1, B-C for V2, C-D for V3). 3. Look up delta vector. 4. Apply changes simultaneously, clamping to 0 if negative.

**Examples**:
- V1 HIGH (A>B): [A+1, B, C, D] (e.g., [7,5,10,6] → [8,5,10,6])
- V2 LOW (B<C): [A, B-1, C-1, D] (e.g., [8,6,10,6] → [7,5,11,6])
- V3 HIGH (C>D): [A, B, C-1, D] (e.g., [7,5,11,6] → [7,5,10,6])

### Delta Vector Validation
Always verify that a valve's delta vector only modifies its assigned tanks (V1: A/B, V2: B/C, V3: C/D). Any change to unassigned tanks violates system constraints.

### Budget Efficiency
Monitor progress toward the goal state. Prioritize valves that address the most imbalanced tanks first to maximize budget efficiency.

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

## Valve Change Vectors

### V1 (A,B)
- HIGH: [0, +1, 0, 0]
- EQUAL: [0, 0, 0, 0]
- LOW: [0, -1, 0, 0]

### V2 (B,C)
- HIGH: [0, 0, -1, +1]
- EQUAL: [-1, 0, -1, 0]
- LOW: [0, 0, +1, 0]

### V3 (C,D)
- HIGH: [0, 0, -1, +1]
- EQUAL: [-1, 0, -1, 0]
- LOW: [0, 0, +1, 0]

