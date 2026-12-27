---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Valve Assignments**: V1 → A/B, V2 → B/C, V3 → C/D
2. **Comparison Case**: Compare left tank to right tank in valve's pair (HIGH if left > right, EQUAL if equal, LOW if left < right)
3. **Delta Derivation**: Use rule table to get delta = rules[action][comparison_case]
4. **Delta Application**: Apply delta vector only to valve's assigned tanks. All updates happen simultaneously: next_state[i] = max(0, before[i] + delta[i])

### Valve-Specific Rules
- **V1 (A/B)**:
  - HIGH (A > B): [0, -1, 0, 0]
  - EQUAL (A = B): [0, 0, 0, 0]
  - LOW (A < B): [0, +1, 0, 0]
- **V2 (B/C)**:
  - HIGH (B > C): [0, 0, -1, 0]
  - EQUAL (B = C): [0, 0, 0, 0]
  - LOW (B < C): [0, 0, +1, 0]
- **V3 (C/D)**:
  - HIGH (C > D): [0, 0, +1, 0]
  - EQUAL (C = D): [0, 0, 0, 0]
  - LOW (C < D): [-1, 0, 0, +1]

### Comparison Case Determination
Compare left and right tanks:
- HIGH if left > right
- EQUAL if left == right
- LOW if left < right

**Example for V3 (C and D):**
- Before [3,8,6,2]: C=6, D=2 → HIGH → apply delta [0,0,+1,0]
