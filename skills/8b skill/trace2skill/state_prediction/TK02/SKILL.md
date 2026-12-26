# Complete skill directory

## File SKILL.md

---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Activation Constraints
Each valve (V1/V2/V3) must be opened exactly once. Track activation counts to prevent duplicates. After activation, its effect is applied once and other valves remain inactive. Always verify the specified valve matches the action before applying delta vectors.

### Valve Assignment Scope
- V1 affects **A and B** only
- V2 affects **B and C** only
- V3 affects **C and D** only

### Delta Vector Application
1. Only modify the two tanks connected to the valve (V1: A/B, V2: B/C, V3: C/D). Do not alter unrelated tanks.
2. For comparison cases (HIGH/EQUAL/LOW), use the same delta vector across all steps for identical cases.
3. Verify the comparison case between the valve's assigned tanks (e.g., B and C for V2) before applying changes.

### Comparison Case Determination
- For valve actions, compare **connected tanks** (e.g., V1 checks A vs B) to determine the delta vector. Use HIGH/EQUAL/LOW based on this comparison.

### Valve Action Protocol
1. **Identify the valve** (V1/V2/V3) and its assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. **Determine comparison_case**:
   - HIGH if left tank > right tank
   - EQUAL if they match
   - LOW if left < right
3. **Look up delta vector** from rules[action][comparison_case] (e.g., V2 HIGH → [-1,0,0,0]).
4. **Apply delta** to all four tanks simultaneously: next_state[i] = max(0, before[i] + delta[i]).

### Goal Verification
After each valve operation, compare the resulting state to the target. If the goal is achieved, terminate immediately. Do not perform additional valve operations.

### Redundant Operation Prevention
If a valve's effect would cause a tank level to exceed the target, avoid opening it again. Each valve may only be opened once per task.

See [transition-rules.md](references/transition-rules.md) for valve-specific delta vectors.

### Delta Examples
- **V2 HIGH**: [7,10,7,7] → [6,10,7,7]
- **V3 EQUAL**: [6,10,7,7] → [5,9,8,7]
- **V2 LOW**: [10,7,11,8] → [9,8,11,9]
- **V3 EQUAL**: [8,8,10,10] → [7,7,11,10]


## File references/transition-rules.md

## Valve Delta Rules
| Valve | Comparison Case | Delta Vector [A, B, C, D] |
|-------|----------------|---------------------------|
| V1    | EQUAL          | [1, 0, 0, -1]             |
| V1    | HIGH           | [0, -1, 0, 1]             |
| V1    | LOW            | [0, 1, 0, 0]              |
| V2    | EQUAL          | [0, 0, 0, 0]              |
| V2    | HIGH           | [1, -1, 0, 0]             |
| V2    | LOW            | [-1, 1, -1, 1]            |
| V3    | EQUAL          | [0, 0, 0, 0]              |
| V3    | HIGH           | [0, 0, -1, 0]             |
| V3    | LOW            | [0, 0, 1, -1]             |

