---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Pairs

Each valve affects only its assigned tanks:
- V1: A and B
- V2: B and C
- V3: C and D

### Comparison-State-Driven Effects

Before opening a valve, compare the left and right tanks in its assigned pair:
- **HIGH**: left > right
- **EQUAL**: left == right
- **LOW**: left < right

The valve's effect depends on this state, not absolute values.

### Valve-Specific Transition Rules

Each valve applies changes based on its assigned tanks' comparison state:

- **V1 (A-B):**
  - HIGH (A > B): A decreases by 1, B increases by 1
  - LOW (A < B): A increases by 1, B decreases by 1
  - EQUAL: No change

- **V2 (B-C):**
  - HIGH (B > C): B decreases by 1, C increases by 1
  - LOW (B < C): B increases by 1, C decreases by 1
  - EQUAL: No change

- **V3 (C-D):**
  - HIGH (C > D): C decreases by 1, D increases by 1
  - LOW (C < D): C increases by 1, D decreases by 1
  - EQUAL: No change

All changes must be applied simultaneously. If any tank's level would be below zero, set it to zero.

### Indirect Effects and Side Effects

Valve actions may affect tanks beyond their assigned pair. Always verify all four tanks (A-D) for changes. For example, V2's HIGH state may indirectly affect D through cascading adjustments.

### Optimization Strategies

- **Sequential Valve Optimization**: Plan multi-step sequences (e.g., V1 → V3 → V2) to handle interdependent adjustments.
- **Alternating Valves**: Use alternating sequences (e.g., V1 then V2) to incrementally adjust multiple tanks without conflicts.
- **Targeted Prioritization**: Prioritize valves directly connected to tanks needing adjustment (e.g., V1 for A/B, V3 for C/D).
