# Complete skill directory

## File SKILL.md

---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Valve-Specific Transition Rules
Each valve has fixed behavior based on the comparison of its assigned tanks:

#### V1 (A vs B)
- **HIGH** (A > B): A decreases by 1, B increases by 1
- **EQUAL**: No changes
- **LOW** (A < B): A increases by 1, B decreases by 1

#### V2 (B vs C)
- **HIGH** (B > C): B decreases by 1, C increases by 1
- **EQUAL**: No changes
- **LOW** (B < C): B increases by 1, C decreases by 1

#### V3 (C vs D)
- **HIGH** (C > D): C decreases by 1, D increases by 1
- **EQUAL**: No changes
- **LOW** (C < D): C increases by 1, D decreases by 1

**Critical Constraint**: Only the tanks assigned to the opened valve can be modified. All other tanks must remain unchanged.

### Directional Consistency for Valve Actions
- **HIGH** (left > right): Water flows from higher to lower. Reduce the higher tank, increase the lower (e.g., V2 with B > C → B-1, C+1).
- **LOW** (left < right): Reverse direction (e.g., V2 with B < C → B+1, C-1).
- **EQUAL**: No change unless explicitly allowed by valve rules (no increases or decreases).

### Non-Negative Level Enforcement
After applying changes, clamp all tank levels to a minimum of 0. If a change would result in a negative value, set it to 0 instead.

### Validation Checkpoints
1. Verify only assigned tanks are modified.
2. Confirm directional changes match comparison outcomes (HIGH/LOW).
3. Ensure EQUAL cases do not trigger unintended increases.
4. Clamp negative levels to 0 after all adjustments.
5. Track budget consumption per action to avoid exhaustion.

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of valid transitions and failure patterns.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Examples of correct and incorrect valve transitions
---

## Valid Transition Examples

### V1 (A/B) - HIGH (A > B)
- Before: [5, 3, 0, 0]
- Action: V1
- After: [4, 4, 0, 0] (A-1, B+1)

### V2 (B/C) - LOW (B < C)
- Before: [0, 2, 5, 0]
- Action: V2
- After: [0, 3, 4, 0] (B+1, C-1)

### V3 (C/D) - EQUAL
- Before: [0, 0, 3, 3]
- Action: V3
- After: [0, 0, 3, 3] (No changes)

## Common Failure Patterns

### Incorrect Tank Modification
- Action: V3 on [0, 5, 3, 3]
- Invalid: B increases to 6 (unrelated to V3)
- Valid: C/D change only (e.g., [0, 5, 2, 4])

### Reversed Direction
- Action: V2 on [0, 9, 4, 0]
- Invalid: C increases to 5 (B > C should reduce B, increase C)
- Valid: B=8, C=5

### EQUAL Case Violation
- Action: V3 on [0, 0, 2, 2]
- Invalid: B increases to 1 (unrelated to V3)
- Valid: C/D remain unchanged

