---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Validate valve-tank assignments** before applying deltas: V1 affects only A/B, V2 affects only B/C, V3 affects only C/D. Reject any changes to unrelated tanks.
2. **Determine comparison case** (HIGH/EQUAL/LOW) between assigned tanks (A/B for V1, B/C for V2, C/D for V3).
3. **Retrieve delta vector** from rule table using [valve][comparison_case]. Apply deltas only to assigned tanks simultaneously.
4. **Clamp all tank levels** to ≥0 using next_state[i] = max(0, before[i] + delta[i]).
5. **Verify final state** matches goal exactly across all four tanks [A, B, C, D].

### Multi-Step Considerations
A single valve action may not achieve the goal. If the resulting state doesn't match the target, consider:
- Reopening the same valve in a different comparison case
- Using other valves that affect the same tanks
- Sequential adjustments across multiple steps

### Valve-specific transition rules

Apply these exact delta patterns based on comparison cases:

- **V1 (A/B)**
  - WHEN A = B: [A-1, B-0, C-0, D-0]
  - WHEN A > B: [A-0, B+1, C-0, D-0]
  - WHEN A < B: [A+1, B-0, C-0, D-0]

- **V2 (B/C)**
  - WHEN B = C: [A+1, B-1, C-0, D-1] (e.g., [5,6,6,5] → [6,5,6,4])
  - WHEN B > C: [A+1, B-1, C-0, D-1]
  - WHEN B < C: [A-0, B+1, C-1, D-0]

- **V3 (C/D)**
  - WHEN C = D: [A+1, B+1, C-1, D-0] (e.g., [5,6,5,5] → [6,7,4,5])
  - WHEN C < D: [A+1, B+1, C-1, D-0]
  - WHEN C > D: [A-0, B+1, C-1, D-0]

**Reference**: See transition-rule-evidence.md for full rule tables and validation examples.

See transition-rules.md for structured delta matrices by valve and comparison case.

## Zero-Cap Enforcement
After applying deltas, clamp all tank levels to ≥0 using: next_state[i] = max(0, before[i] + delta[i]). This must be done simultaneously for all tanks.

## Comparison-Case Delta Lookup
The delta vector depends on both the valve and comparison case (HIGH/EQUAL/LOW). Example rule table format:

```plaintext
rules = {
  'V1': {
    'HIGH': [0, -1, 0, 0],
    'EQUAL': [-1, -1, 0, 0],
    'LOW': [1, -1, 0, 0]
  },
  'V2': {
    'HIGH': [0, 0, -1, 0],
    'EQUAL': [0, -1, -1, 0],
    'LOW': [0, 1, -1, 0]
  },
  'V3': {
    'HIGH': [0, 0, 0, -1],
    'EQUAL': [0, 0, -1, -1],
    'LOW': [0, 0, 1, -1]
  }
}
```

**Procedure:**
1. Identify valve and comparison case
2. Look up delta vector from rule table
3. Apply vector to assigned tanks only

## Valve-Specific Tank Affinity
Each valve affects only its assigned tanks:
- V1: A and B
- V2: B and C
- V3: C and D

**Critical:** Delta vectors must only modify these tanks. Any change to unrelated tanks indicates rule table misapplication.
