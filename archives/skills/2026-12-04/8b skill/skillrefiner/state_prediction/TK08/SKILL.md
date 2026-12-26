## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Behavior Rules
- **V1 (A-B):** When A < B (LOW), B decreases by 1; when A = B (EQUAL), A increases by 1 and B decreases by 1; when A > B (HIGH), B increases by 1. Clamp all levels to ≥0.
- **V2 (B-C):** When B > C (HIGH), B decreases by 1 and C increases by 1; when B = C (EQUAL), B decreases by 1 and C increases by 1; when B < C (LOW), C decreases by 1.
- **V3 (C-D):** When C < D (LOW), C decreases by 1 and D increases by 1; when C = D (EQUAL), C decreases by 1 and D increases by 1; when C > D (HIGH), D decreases by 1 and C increases by 1.

### Guardrails
- Valve effects are confined to their assigned tanks (V1:A/B, V2:B/C, V3:C/D). No other tanks may be modified.
- All changes are applied simultaneously. If a resulting level is below zero, set it to zero.
- All comparison cases (HIGH/EQUAL/LOW) for each valve must be explicitly observed before applying transitions.