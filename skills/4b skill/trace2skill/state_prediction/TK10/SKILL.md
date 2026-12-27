---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Usage
- Track opened valves strictly: each must be opened exactly once in sequence. Reusing valves is invalid.

### Valve Assignments
- V1: Tanks A and B
- V2: Tanks B and C
- V3: Tanks C and D

### Valve Usage Check
Ensure each valve is opened exactly once. Repeating valves invalidates transitions.

### Comparison Case Determination
For the specified valve, compare its assigned tanks (e.g., V3 compares C and D) to determine the comparison_case (HIGH, EQUAL, LOW) based on their before-state values.

### Delta Vector Lookup
Use the rule table to get delta = rules[action][comparison_case]. Apply this delta only to the valve's assigned tanks (e.g., V1 affects A/B, V2 affects B/C, V3 affects C/D).

### Simultaneous Delta Application
Apply all four tank changes at once using next_state[i] = max(0, before[i] + delta[i]). Ensure delta vectors are non-zero (valve must produce change).

### Delta Rules

- **V1**: [0, 0, 0, 0] (no effect)
- **V2 LOW**: [0, 0, 0, 1] (B < C)
- **V2 EQUAL**: [0, -1, 0, 1] (B = C)
- **V3 EQUAL**: [1, 1, 0, -1] (C = D)

Always compare tanks before action: V1(A,B), V2(B,C), V3(C,D). Use these deltas for exact state transitions.

1. Identify the specified valve (V1, V2, or V3) from the action.
2. For V1: Compare A and B; for V2: Compare B and C; for V3: Compare C and D. Use HIGH/EQUAL/LOW based on left > right / equal / left < right.
3. Retrieve delta vector from rules[action][comparison_case].
4. Apply delta to all four tanks: next_state[i] = max(0, before[i] + delta[i]).

### Valve Delta Rules

| Valve | Comparison | Delta [A,B,C,D] |
|-------|------------|------------------|
| V1    | EQUAL      | [0, +1, 0, 0]    |
| V2    | HIGH       | [0, -1, 0, -1]   |
| V3    | LOW        | [0, 0, 0, +1]    |

### Example Success Cases
- V2 with HIGH: [4,9,4,3] → [5,8,4,2] (delta [1,-1,0,-1])
- V3 with HIGH: [5,8,4,2] → [5,9,3,2] (delta [0,1,-1,0])
- V1 with LOW: [5,9,3,2] → [5,8,3,3] (delta [0,-1,0,0])

### Specific Delta Rules

V1 (A/B): 
- LOW (A < B): [0, -1, 0, +1]
- HIGH (A > B): [0, +1, 0, -1]
- EQUAL (A = B): [0, 0, 0, 0]

V2 (B/C): 
- HIGH (B > C): [0, -1, 0, -1]
- LOW (B < C): [0, +1, 0, +1]
- EQUAL (B = C): [0, 0, 0, 0]

V3 (C/D): 
- HIGH (C > D): [0, +1, -1, 0]
- LOW (C < D): [0, -1, +1, 0]
- EQUAL (C = D): [0, 0, 0, 0]
