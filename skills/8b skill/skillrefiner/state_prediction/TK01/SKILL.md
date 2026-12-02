tk01-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Rules
For each valve:
- **V1 (A-B):** 
  - If A > B (HIGH): A+1, B→B
  - If A == B (EQUAL): B+1, A→A
  - If A < B (LOW): B+1, A→A
- **V2 (B-C):** 
  - If B > C (HIGH): B+1, C→C
  - If B == C (EQUAL): C+1, B→B
  - If B < C (LOW): C+1, B→B
- **V3 (C-D):** 
  - If C > D (HIGH): C+1, D→D
  - If C == D (EQUAL): D+1, C→C
  - If C < D (LOW): D+1, C→C

All changes apply simultaneously to all four tanks with zero-based flooring.