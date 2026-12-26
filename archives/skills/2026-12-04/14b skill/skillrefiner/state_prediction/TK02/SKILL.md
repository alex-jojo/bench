## Transition rules

**Valve-specific state changes (explicitly observed):**
- **V1 (A/B):**
  - HIGH (A > B): Decrease A by 1, increase D by 1.
  - EQUAL (A = B): Increase A by 1, decrease D by 1.
  - LOW (A < B): Increase A by 1.
- **V2 (B/C):**
  - HIGH (B > C): Decrease A by 1.
  - EQUAL (B = C): No change.
  - LOW (B < C): Increase B by 1, decrease A by 1, increase D by 1.
- **V3 (C/D):**
  - HIGH (C > D): Increase C by 1.
  - EQUAL (C = D): Increase C by 1.
  - LOW (C < D): Decrease A by 1, decrease C by 1.

**Guardrails:**
1. Only apply rules for comparison states (HIGH/EQUAL/LOW) explicitly observed in the clusters.
2. Changes must only affect tanks explicitly assigned to the valve (V1: A/B; V2: B/C; V3: C/D) unless explicitly documented (e.g., V2 affecting A in LOW state).