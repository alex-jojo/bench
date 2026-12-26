# Complete skill directory

## File SKILL.md

---
name: tk05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
- V1 affects only tanks A and B
- V2 affects only tanks B and C
- V3 affects only tanks C and D

### Comparison-Based Valve Behavior
1. Compare assigned tanks (e.g., A vs B for V1) to determine HIGH, EQUAL, or LOW
2. Apply predefined four-tank changes based on valve and comparison result
3. Only modify tanks explicitly assigned to the valve
4. Clamp negative levels to 0 after changes

### Valve-Specific Transfer Rules

Each valve adjusts connected tanks based on their comparison:

- **V1 (A-B)**:
  - HIGH (A > B): A -= 1, B += 1
  - LOW (A < B): A += 1, B -= 1
  - EQUAL: No change

- **V2 (B-C)**:
  - HIGH (B > C): B -= 1, C += 1
  - LOW (B < C): B += 1, C -= 1
  - EQUAL: No change

- **V3 (C-D)**:
  - HIGH (C > D): C -= 1, D += 1
  - LOW (C < D): C += 1, D -= 1
  - EQUAL: No change

All changes occur simultaneously. If a tank would go below zero, set it to zero.

### Coordinated Changes Requirement
All tank level adjustments must happen simultaneously. Never apply partial changes to connected tanks during a valve operation.

### Validation Checkpoints
- Verify only assigned tanks changed (e.g., V1 → A/B only)
- Confirm changes match the valve's predefined pattern for the detected comparison
- Ensure negative levels are clamped to 0
- Pre-action target check: Skip action if target state is already achieved for affected tanks
- Iterative planning: Calculate required steps for multi-step goals

See [references/valve-rules.md](references/valve-rules.md) for detailed valve-specific change patterns and comparison-based tables.

### Sequential Valve Planning

Multiple valve actions can be combined to achieve cumulative adjustments. When planning:
1. Prioritize valves that directly address imbalances in connected tanks.
2. Validate intermediate states after each valve action to ensure progress toward the target.

### Cascading Effects
After modifying directly connected tanks, check for secondary changes in non-connected tanks (e.g., V1 affecting D). Document all indirect adjustments.

- See [valve-logic](references/valve-logic.md) for detailed operation rules and examples.


## File references/valve-logic.md

---
name: valve-logic
description: Detailed rules for valve operations and tank adjustments
---

## Valve Operation Rules

### V1 (A-B)
- **Connected Tanks**: A, B
- **Change Rules**:
  - A < B (LOW): A += 1, B -= 1
  - A > B (HIGH): A -= 1, B += 1
  - A == B (EQUAL): No change
- **Example**: [6,10,10,10] → [7,9,10,10]

### V2 (B-C)
- **Connected Tanks**: B, C
- **Change Rules**:
  - B < C (LOW): B += 1, C -= 1
  - B > C (HIGH): B -= 1, C += 1
  - B == C (EQUAL): No change
- **Example**: [10,12,10,10] → [10,11,11,10]

### V3 (C-D)
- **Connected Tanks**: C, D
- **Change Rules**:
  - C < D (LOW): C += 1, D -= 1
  - C > D (HIGH): C -= 1, D += 1
  - C == D (EQUAL): No change
- **Example**: [10,10,10,10] → [10,10,11,9]

## File references/valve-rules.md

```markdown
# Valve-Specific Change Patterns

Each valve has fixed four-tank changes for each comparison case:

## V1 (A/B)
| Comparison | A Change | B Change | C Change | D Change |
|----------|---------|---------|---------|---------|
| HIGH     | -1      | +1      | 0       | 0       |
| EQUAL    | 0       | 0       | 0       | 0       |
| LOW      | +1      | -1      | 0       | 0       |

## V2 (B/C)
| Comparison | B Change | C Change | A Change | D Change |
|----------|---------|---------|---------|---------|
| HIGH     | -1      | +1      | 0       | 0       |
| EQUAL    | 0       | 0       | 0       | 0       |
| LOW      | +1      | -1      | 0       | 0       |

## V3 (C/D)
| Comparison | C Change | D Change | A Change | B Change |
|----------|---------|---------|---------|---------|
| HIGH     | -1      | +1      | 0       | 0       |
| EQUAL    | 0       | 0       | 0       | 0       |
| LOW      | +1      | -1      | 0       | 0       |
```

