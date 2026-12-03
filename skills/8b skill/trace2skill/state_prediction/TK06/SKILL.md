# Complete skill directory

## File SKILL.md

---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- V1: A (left) and B (right)
- V2: B (left) and C (right)
- V3: C (left) and D (right)

### Comparison Logic
Valve effects depend on relative levels of its assigned tanks:
- **HIGH**: left > right → adjust per valve's fixed pattern
- **EQUAL**: left = right → adjust per valve's fixed pattern
- **LOW**: left < right → adjust per valve's fixed pattern

⚠️ **Never** apply valve effects to unassigned tanks.

### Valve Effect Rules
1. **V1 (A-B)**: If A < B, increase A by 1; if A > B, decrease B by 1; else no change.
2. **V2 (B-C)**: If B < C, increase B by 1; if B > C, decrease C by 1; else no change.
3. **V3 (C-D)**: If C < D, increase C by 1; if C > D, decrease D by 1; else no change.

Always apply all tank changes simultaneously. Set negative levels to 0.

### Strategic Adjustment Guidelines
1. **Discrepancy Prioritization**: Address the tank pair with the largest level difference first to minimize cascading errors.
2. **Iterative Valve Use**: Apply valves in sequences (e.g., V2 → V3 → V1) to maintain stability through intermediate states.
3. **Zero Boundary Handling**: Anticipate zero limits: If a tank's level would drop below zero, adjust steps to stabilize it at zero before finalizing changes.

### Key Strategies
- **Balance Connected Tanks**: When connected tanks (e.g., B/C) are equal, opening V2/V3 enables upstream adjustments (e.g., increasing A). Always check if balancing creates indirect modification opportunities.
- **Iterative Valve Use**: Sequentially apply valves to exploit state transitions (e.g., A>B → EQUAL) for gradual progress. Track how each action shifts tank relationships.
- **Equal-State Indirect Adjustments**: When a valve's connected tanks are equal, opening it may indirectly affect non-connected tanks (e.g., V1 reducing C). Verify all four tanks post-action.

### Validation Steps
1. Compare pre-action levels for all tank pairs
2. Apply valve-specific delta rules simultaneously
3. Clamp negative values to zero
4. Verify all four tanks' final states

- [transition-rule-evidence](references/transition-rule-evidence.md)

- [valve-adjustment-patterns](references/valve-adjustment-patterns.md)


## File references/transition-rule-evidence.md

---
title: transition-rule-evidence
---

## Valve Connection Examples
- V1 (A-B): If A > B → A-1, B+1; if A < B → A+1, B-1; else no change
- V2 (B-C): Similar logic for B-C
- V3 (C-D): Similar logic for C-D

## Error Prevention
Always verify valve connections before applying changes. Misapplying effects to wrong tanks causes inconsistent state transitions.

## File references/valve-adjustment-patterns.md

## Valve Adjustment Patterns

### V1 (A/B)
- A > B (HIGH): A+1, B-1
- A == B (EQUAL): A+0, B+0
- A < B (LOW): A-1, B+1

### V2 (B/C)
- B < C (LOW): B+1, C-1
- B == C (EQUAL): B+0, C+0
- B > C (HIGH): B-1, C+1

### V3 (C/D)
- C > D (HIGH): C+1, D-1
- C == D (EQUAL): C+0, D+0
- C < D (LOW): C-1, D+1

### Zero Boundaries
All adjustments clamp tank levels to ≥0. For example, if C=0 and V3 is opened (C < D), C remains 0 and D+1.

