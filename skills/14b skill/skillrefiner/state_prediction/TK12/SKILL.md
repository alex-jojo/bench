## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

**Valve-specific deterministic rules:**
- **V1 (A-B):**
  - HIGH (A > B): A-1, C+1
  - EQUAL: A-1, others unchanged
  - LOW (A < B): No change (default)
- **V2 (B-C):**
  - HIGH (B > C): A+1, B-1, D-1
  - EQUAL: Minimal adjustments (e.g., B-1, C+1)
  - LOW (B < C): C+1, D-1
- **V3 (C-D):**
  - HIGH (C > D): B+1, C-1
  - EQUAL: No change (default)
  - LOW (C < D): A+1, B+1, C-1

**Guardrails:**
- Only apply rules for comparison states explicitly confirmed by observations.
- Reject assumptions about untested states (e.g., do not infer V1 behavior for A>HIGH without explicit observational support).