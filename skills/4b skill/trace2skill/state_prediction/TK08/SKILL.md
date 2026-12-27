---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Delta Rules
For each valve and comparison case:
- **V1 (A/B)**: [0, -1, 0, 0] for LOW (A < B), [0, 0, 0, 0] for HIGH/EQUAL
- **V2 (B/C)**: [0, -1, +1, 0] for HIGH (B > C), [0, 0, 0, 0] for EQUAL/LOW
- **V3 (C/D)**: [0, 0, +1, -1] for LOW (C < D), [0, 0, 0, 0] for HIGH/EQUAL

**Warning**: Only modify the two tanks associated with the valve. Use next_state[i] = max(0, before[i] + delta[i]) for all tanks simultaneously.

### Step-by-Step Process
1. Identify the specified valve (V1/V2/V3)
2. Compare left-right tanks for valve's pair: HIGH if left > right, EQUAL if same, LOW if left < right
3. Look up delta vector from rule table: rules[action][comparison_case]
4. Apply all four changes simultaneously: next_state[i] = max(0, before[i] + delta[i])
5. Verify after state matches expected transitions.

Example: V2 in HIGH case (B>C) uses delta [0, -1, +1, 0]

### Valve Behavior

V1:
- LOW (A < B): B-1, D+1
- EQUAL (A = B): A+1, B-1, C-1
- HIGH (A > B): B+1

V2:
- LOW (B < C): C-1, D+1
- EQUAL (B = C): B+1, C-1, D-1
- HIGH (B > C): C+1

V3:
- LOW (C < D): D-1
- EQUAL (C = D): C+1, D-1
- HIGH (C > D): D+1

Apply deltas simultaneously, clamping to 0 if negative.
