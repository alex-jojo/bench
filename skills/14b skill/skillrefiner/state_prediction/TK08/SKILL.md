## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-specific rules with strict assignment guardrails

**V1 (A-B):**
- LOW: Decrease B by 1 (A/B only)
- EQUAL: Increase A by 1, decrease B by 1 (A/B only)
- HIGH: Increase B by 1 (A/B only)

**V2 (B-C):**
- EQUAL: Decrease A by 1, decrease B by 1 (B/C only, A is exception per validated pattern)
- HIGH: Increase B by 1, decrease C by 1 (B/C only)

**V3 (C-D):**
- HIGH: Decrease D by 1 (C/D only)
- LOW: Decrease C by 1, increase D by 1 (C/D only)

### Guardrails
1. Only tanks explicitly assigned to the opened valve may change (V1: A/B, V2: B/C, V3: C/D)
2. No changes to non-assigned tanks (e.g., D during V1, A during V3)
3. All comparison states (HIGH/EQUAL/LOW) must be explicitly validated before application