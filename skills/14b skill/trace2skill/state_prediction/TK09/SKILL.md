# Complete skill directory

## File SKILL.md

---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve-Specific Tank Isolation
Only the tanks connected to the active valve may be modified:
- **V1 (A-B):** Affects tanks A and B exclusively
- **V2 (B-C):** Affects tanks B and C exclusively
- **V3 (C-D):** Affects tanks C and D exclusively
Any changes to unrelated tanks during valve operations are invalid and must be rejected.


### Comparison-Driven Behavior
Valve actions depend on pre-action comparisons between assigned tanks:
- **HIGH** (left > right): decrease left, increase right
- **EQUAL**: no change
- **LOW** (left < right): increase left, decrease right
Example: For V3 (C/D), if C=1 (LOW) vs D=12, C increases by 1 and D decreases by 1.


### Validation Checkpoints
After applying changes, verify:
1. Only the valve's connected tanks were modified
2. Directionality matches the comparison result (HIGH → left ↓ right ↑, LOW → left ↑ right ↓)
3. No tank levels fall below zero (set to zero if necessary)


### Simultaneous Updates and Clamping
All changes from a valve action must apply to their assigned tanks simultaneously. After applying changes, any tank level below zero is set to zero.


### Systematic Adjustment Process
Track each tank's progress toward its target iteratively. After each valve action, verify that all tanks are moving toward their goals. Prioritize valves that directly influence tanks farthest from their target levels. Use repeated valve actions under consistent comparison conditions for precise adjustments.

See [references/valve-behavior-examples.md](references/valve-behavior-examples.md) for detailed case studies of each valve's expected behavior under different comparison outcomes.


## File references/valve-behavior-examples.md

---
name: valve-behavior-examples
description: Detailed examples of valve actions under different comparison outcomes
---

## Valve Behavior Examples

### V1 (A-B) Examples
| Before State | Comparison | Action | After State |
|--------------|------------|--------|-------------|
| [5, 3]       | A > B (HIGH) | Transfer A→B | [4, 4] |
| [2, 7]       | A < B (LOW)  | Transfer B→A | [3, 6] |
| [4, 4]       | EQUAL      | No change | [4, 4] |

### V2 (B-C) Examples
| Before State | Comparison | Action | After State |
|--------------|------------|--------|-------------|
| [3, 5, 2]    | B > C (HIGH) | Transfer B→C | [3, 4, 3] |
| [1, 2, 6]    | B < C (LOW)  | Transfer C→B | [1, 3, 5] |
| [2, 4, 4]    | EQUAL      | No change | [2, 4, 4] |

### V3 (C-D) Examples
| Before State | Comparison | Action | After State |
|--------------|------------|--------|-------------|
| [3, 5, 2, 1] | C > D (HIGH) | Transfer C→D | [3, 5, 1, 2] |
| [3, 5, 1, 6] | C < D (LOW)  | Transfer D→C | [3, 5, 2, 5] |
| [3, 5, 4, 4] | EQUAL      | No change | [3, 5, 4, 4] |

