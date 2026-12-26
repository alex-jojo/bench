## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Behavior Rules
- **V1 (A/B)**: 
  - HIGH (A > B): A+1, B-1
  - EQUAL (A == B): A-1, B+1
  - LOW (A < B): A+1, B-1
- **V2 (B/C)**: 
  - HIGH (B > C): B-1, C+1
  - EQUAL (B == C): B+1, C+1
  - LOW (B < C): B+1, C-1
- **V3 (C/D)**: 
  - HIGH (C > D): C-1, D+1
  - EQUAL (C == D): C+1, D+1
  - LOW (C < D): C+1, D-1

### Constraints
- Changes apply only to directly connected tanks (V1: A/B, V2: B/C, V3: C/D)
- All adjustments occur simultaneously
- Resulting levels cannot drop below zero

### Guardrails
- Explicitly handle all HIGH/EQUAL/LOW states for each valve
- No unintended modifications to unconnected tanks