## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

**Valve-specific rules with strict conditions:**
- **V1 (A/B):** When A > B (HIGH), increment A by 1 and leave B unchanged. Only A and B may change.
- **V2 (B/C):** When B > C (HIGH), increment D by 1; when B = C (EQUAL), decrement C by 1. Only B, C, and D may change.
- **V3 (C/D):** When C < D (LOW), decrement C by 1 and increment D by 1. Only C and D may change.

**Guardrails:**
1. Only apply observed valve behavior rules when the current tank comparison (HIGH/EQUAL/LOW) exactly matches the conditions under which the rule was observed.
2. Only the tanks explicitly assigned to the valve (V1: A/B, V2: B/C, V3: C/D) may change during an action. All other tanks must remain unchanged.
3. Changes to tanks outside the valve's assigned scope (e.g., V1 affecting D) are invalid and must be rejected.