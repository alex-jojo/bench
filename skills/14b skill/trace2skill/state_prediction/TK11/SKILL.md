# Complete skill directory

## File SKILL.md

---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Delta Rules

Apply the following deltas based on valve and comparison case (from [references/transition-rules.md](references/transition-rules.md)):

| Valve | Case | Delta Vector (A, B, C, D) | Affected Tanks |
|-------|------|---------------------------|----------------|
| V1    | HIGH | [0, +1, 0, 0]             | B              |
| V1    | EQUAL| [0, 0, 0, 0]              | None           |
| V1    | LOW  | [+1, 0, 0, 0]             | A              |
| V2    | HIGH | [0, 0, +1, 0]             | C              |
| V2    | EQUAL| [0, -1, +1, 0]            | B, C           |
| V2    | LOW  | [0, +1, -1, 0]            | B, C           |
| V3    | HIGH | [0, 0, -1, +1]            | C, D           |
| V3    | EQUAL| [0, 0, 0, 0]              | None           |
| V3    | LOW  | [0, 0, +1, -1]            | C, D           |

### Validation Checkpoints
1. Verify the valve's assigned tanks match the comparison case (e.g., V3 compares C vs D)
2. Confirm delta changes only affect the valve's assigned tanks
3. Clamp negative values to zero after applying deltas
4. Validate delta scope post-application: no tanks outside the valve's assigned pair should be modified
5. Check target alignment: avoid using a valve if it would counterproductively alter a tank that has already reached its goal

### Target Completion Checks
- After achieving a tank's goal value, verify no further modifications are needed.
- Calculate required steps for non-target tanks based on delta vectors (e.g., 2 steps for D=10 → 8 with V2's -1 per HIGH case).

## Valve-Tank Assignments

Each valve affects only its designated pair of tanks:
- **V1**: A and B
- **V2**: B and C
- **V3**: C and D

**Critical Rule**: Delta changes must only modify these pairs. Unrelated tanks (e.g., B for V3) must remain unchanged.

For detailed delta vectors per comparison case (LOW/EQUAL/HIGH), see [references/transition-rules.md](references/transition-rules.md)


## File references/transition-rules.md

# Valve-Case Delta Reference Table

This table defines the exact level changes for each valve and comparison case:

| Valve | Case | Delta Vector (A, B, C, D) |
|-------|------|---------------------------|
| V1    | HIGH | [0, +1, 0, 0]             |
| V1    | EQUAL| [0, 0, 0, 0]              |
| V1    | LOW  | [+1, 0, 0, 0]             |
| V2    | HIGH | [0, 0, +1, 0]             |
| V2    | EQUAL| [0, -1, +1, 0]            |
| V2    | LOW  | [0, +1, -1, 0]            |
| V3    | HIGH | [0, 0, -1, +1]            |
| V3    | EQUAL| [0, 0, 0, 0]              |
| V3    | LOW  | [0, 0, +1, -1]            |

