# Complete skill directory

## File SKILL.md

---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: Tanks A & B
- V2: Tanks B & C
- V3: Tanks C & D

### Comparison Case Handling
- For the valve's assigned tanks, compare left and right levels (HIGH if left > right, EQUAL if equal, LOW if left < right).

### Delta Application
- Apply the delta vector to all four tanks [A, B, C, D] simultaneously: next_state[i] = max(0, before[i] + delta[i]).

### Step-by-Step Process
1. Identify the specified valve (V1/V2/V3) based on the action.
2. Compare tanks assigned to the valve:
   - V1 (A/B): HIGH if A > B, EQUAL if A = B, LOW if A < B
   - V2 (B/C): HIGH if B > C, EQUAL if B = C, LOW if B < C
   - V3 (C/D): HIGH if C > D, EQUAL if C = D, LOW if C < D
3. Apply the precomputed delta vector for this valve and comparison case.
4. Update all four tanks [A, B, C, D] simultaneously using `max(0, before[i] + delta[i])`.

### Key Patterns
- Valves affect all four tanks globally, not just their assigned pair
- Repeated use in same comparison case adds delta predictably
- EQUAL cases require incremental adjustments
- Clamp negative values to zero after all updates

See [Guide](references/guide.md) for detailed transition rule examples.


## File references/guide.md

# Transition Rule Examples

## V1 (A/B) Example
- Before: [2, 3] (A < B → LOW)
- Delta: [1, 1]
- After: [3, 4]

## V2 (B/C) Example
- Before: [3, 2] (B > C → HIGH)
- Delta: [-1, 1]
- After: [3, 3]

## V3 (C/D) Example
- Before: [4, 1] (C > D → HIGH)
- Delta: [0, -1, +1, 0]
- After: [4, 0, 5, 0]

