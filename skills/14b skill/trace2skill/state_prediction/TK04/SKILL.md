# Complete skill directory

## File SKILL.md

---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D
Any change must only occur in these assigned tanks. Modifying other tanks is invalid.

### Comparison-Driven Valve Behavior
Before opening a valve, compare the levels of its assigned tanks:
- **HIGH**: left > right → apply +1 to left, -1 to right
- **EQUAL**: no change
- **LOW**: left < right → apply -1 to left, +1 to right
Changes must strictly follow this pattern and only affect assigned tanks.

### Zero-Clipping Rule
After applying changes, set any tank level below zero to exactly zero.

### Valve-Specific Adjustment Rules
Each valve adjusts its assigned tanks based on their comparison:

- **V1 (A-B)**:
  - A < B → A+1, B-1
  - A = B → No change
  - A > B → A-1, B+1

- **V2 (B-C)**:
  - B < C → B+1, C-1
  - B = C → No change
  - B > C → B-1, C+1

- **V3 (C-D)**:
  - C < D → C+1, D-1
  - C = D → No change
  - C > D → C-1, D+1

All changes occur simultaneously. If a tank would go below zero, set it to zero.

### Final State Validation
After all actions, explicitly verify that every tank level matches the goal state. If any tank exceeds or falls short, adjust and revalidate.

See [references/valve-rules.md](references/valve-rules.md) for detailed change patterns per valve-comparison pair.

### Sequential Strategies
Use multi-step sequences to balance tanks incrementally. Example: V2 → V1 → V3 → V2. Prioritize critical pairs (e.g., B-C) first. For detailed examples, see [references/sequential-valve-strategies.md](references/sequential-valve-strategies.md)

### Validate Predicted Changes
After determining the valve's effect, verify that all tank levels remain nonnegative (set to zero if negative) and match expected transitions. Always check all four tanks post-action.

### Equal Tanks & Symmetric Adjustments
- Opening a valve shared by two EQUAL tanks (e.g., B = C) increases both by +1. This is a reliable method for simultaneous, symmetric adjustments.
- When a valve's assigned tanks are EQUAL (e.g., B = C for V2), symmetric adjustments (e.g., +1 to both) are possible. Prioritize this pattern for efficient balancing.


## File references/sequential-valve-strategies.md

---
name: sequential-valve-strategies
description: Examples of multi-step valve sequences for balancing tanks.
---

## Sequential Valve Use Patterns

### Example 1: Balancing B and C First
1. Use **V2** to equalize B and C (e.g., if B > C, V2 decreases B and increases C).
2. Use **V1** to adjust A and B (e.g., if A < B, V1 increases A and decreases B).
3. Use **V3** to finalize C and D.

### Example 2: Indirect Adjustment via V1
- Opening **V1** when A = B may indirectly increase C. Use this to increment C without directly acting on it.

### Key Principle
Always monitor all four tanks after each valve action, as earlier steps may affect later targets.

## File references/valve-rules.md

---
name: valve-rules
description: Detailed change patterns for each valve-comparison scenario
---

## Valve-Specific Change Patterns

### V1 (A-B comparison)
| Comparison | A Change | B Change |
|----------|---------|---------|
| HIGH (A > B) | -1 | +1 |
| EQUAL | 0 | 0 |
| LOW (A < B) | +1 | -1 |

### V2 (B-C comparison)
| Comparison | B Change | C Change |
|----------|---------|---------|
| HIGH (B > C) | -1 | +1 |
| EQUAL | 0 | 0 |
| LOW (B < C) | +1 | -1 |

### V3 (C-D comparison)
| Comparison | C Change | D Change |
|----------|---------|---------|
| HIGH (C > D) | -1 | +1 |
| EQUAL | 0 | 0 |
| LOW (C < D) | +1 | -1 |

**Note**: Changes must only affect the tanks listed in the valve's assigned pair (V1: A/B, V2: B/C, V3: C/D). All changes occur simultaneously, and negative levels are clamped to 0.

