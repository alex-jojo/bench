## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Rules
- **V1 (A-B):** 
  - If A > B (HIGH): A+1, B same
  - If A = B (EQUAL): A+1, B-1
  - If A < B (LOW): B+1
- **V2 (B-C):** 
  - If B = C (EQUAL): B-1, C+1
  - If B < C (LOW): B-1, C+1
- **V3 (C-D):** 
  - If C = D (EQUAL): C-1, D+1
  - If C < D (LOW): C+1, D same

### Guardrails
- Only apply valve effects for comparison states explicitly observed in validated traces
- All changes occur simultaneously; no tank level may drop below zero