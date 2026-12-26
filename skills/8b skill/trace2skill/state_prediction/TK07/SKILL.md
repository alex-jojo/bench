---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Comparison Case Verification
1. Confirm comparison case (HIGH/EQUAL/LOW) between connected tanks for the action valve: 
   - V1: Compare A and B
   - V2: Compare B and C
   - V3: Compare C and D

### Step-by-step process
1. Identify the specified valve (V1/V2/V3) and its assigned tanks (A/B for V1, B/C for V2, C/D for V3).
2. Compare the relevant tanks in the before state: HIGH if left > right, EQUAL if equal, LOW if left < right.
3. Use the valve's fixed change vector from the rules table for the identified comparison case.
4. Apply the delta to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i]).

### Delta Vector Scope
Apply the full delta vector to all four tanks ([A, B, C, D]) simultaneously. The comparison case determines the delta vector (rules[action][comparison_case]), but all tanks receive the same change. Never apply deltas selectively to non-assigned tanks.

### Valve Delta Rules
- **V1 (A/B)**:
  - HIGH (A > B): [0, -1, +1, 0]
  - EQUAL (A == B): [0, 0, 0, 0]
  - LOW (A < B): [0, +1, -1, 0]
- **V2 (B/C)**:
  - HIGH (B > C): [-1, 0, +1, 0]
  - EQUAL (B == C): [0, 1, 1, 0]
  - LOW (B < C): [0, +1, -1, 0]
- **V3 (C/D)**:
  - HIGH (C > D): [-1, 0, 0, +1]
  - EQUAL (C == D): [0, 0, 0, 0]
  - LOW (C < D): [0, 0, +1, -1]

### Sequence Impact
Prioritize valves that directly address tank imbalances. Opening valves in suboptimal order (e.g., prioritizing V1 over V2 for B) can negate progress. Always validate delta effects on all tanks before proceeding.
