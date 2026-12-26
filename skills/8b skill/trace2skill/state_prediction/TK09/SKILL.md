---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Assignments
- **V1** affects tanks A and B (compare A vs B)
- **V2** affects tanks B and C (compare B vs C)
- **V3** affects tanks C and D (compare C vs D)

### Comparison Case Dependency
Determine the comparison case (HIGH/EQUAL/LOW) based on the before state of the valve's assigned tanks. Delta vectors depend on this case and must be applied to all four tanks simultaneously.

### Delta Vector Validation
Before applying deltas, verify that the vector aligns with the valve's assigned tanks. For V1 (A/B), V2 (B/C), V3 (C/D), only the corresponding tanks should be modified. If a delta affects unintended tanks (e.g., V2 modifying D), recheck the rule table and comparison case.

### Delta Application Rule
When opening a valve, apply the delta vector determined by its assigned tanks' comparison (A/B for V1, B/C for V2, C/D for V3). This vector affects **all four tanks simultaneously**, not just the connected ones. For example, V3 (C/D) uses C vs D comparison to select a delta for [A, B, C, D].

### Valve Delta Rules

- **V1 (A/B)**: 
  - HIGH (A > B): [-1, +1, 0, 0]
  - EQUAL (A = B): [0, 0, 0, 0]
  - LOW (A < B): [+1, -1, 0, 0]

- **V2 (B/C)**: 
  - HIGH (B > C): [0, -1, +1, 0]
  - EQUAL (B = C): [0, 0, 0, 0]
  - LOW (B < C): [0, +1, -1, 0]

- **V3 (C/D)**: 
  - HIGH (C > D): [0, 0, -1, +1]
  - EQUAL (C = D): [0, 0, 0, 0]
  - LOW (C < D): [0, 0, +1, -1]

### Step-by-step Process
1. **Identify the valve** (V1/V2/V3) and its assigned tanks:
   - V1: A & B
   - V2: B & C
   - V3: C & D
2. **Determine comparison_case**:
   - Compare left tank vs right tank (e.g., A vs B for V1)
   - Use HIGH (left > right), EQUAL (match), or LOW (left < right)
3. **Find delta vector** from rules[action][comparison_case] (e.g., V1 in LOW case uses [+1, -1, 0, 0])
4. **Apply delta to all four tanks** in [A, B, C, D] order
5. **Clamp values to zero** if any tank falls below zero

**Note**: Always use the original before state for comparison and apply deltas simultaneously.

**Critical Warning**: V2's HIGH case ([B > C]) increases B by +1 and decreases C by -1. Never prioritize B's gain over C's stability.
