```markdown
---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Effects
V1: If A > B (HIGH), increase A by +1; if A < B (LOW), increase B by +1; if A = B (EQUAL), increase B by +1.
V2: If B > C (HIGH), increase B by +1; if B < C (LOW), decrease B by -1 and increase C by +1; if B = C (EQUAL), increase B by +1.
V3: If C < D (LOW), decrease C by -1 and increase D by +1; if C = D (EQUAL), increase D by +1; if C > D (HIGH), decrease C by -1 and increase D by +1.

### Guardrails
- Valve effects must only modify tanks explicitly assigned to the valve (V1: A/B, V2: B/C, V3: C/D)
- All comparison cases (HIGH, EQUAL, LOW) must be evaluated for each valve
```