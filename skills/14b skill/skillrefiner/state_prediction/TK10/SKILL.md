## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-specific rules with strict tank assignments

**V1 (A/B):**
- HIGH (A>B): A+1, B-1
- EQUAL (A=B): B+1
- LOW (A<B): B-1, A+1

**V2 (B/C):**
- HIGH (B>C): B-1, C+1
- EQUAL (B=C): B-1, C+1
- LOW (B<C): C+1

**V3 (C/D):**
- HIGH (C>D): C-1, D+1
- EQUAL (C=D): C+1, D-1
- LOW (C<D): D-1

### Guardrails

1. Only the tanks explicitly assigned to the valve may be modified during its operation (V1: A/B, V2: B/C, V3: C/D). No other tanks may change state as a result of valve activation.
2. Valve transitions must follow fixed, pre-defined per-valve/per-comparison-state rules with no exceptions.