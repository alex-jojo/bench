---
name: state-prediction-tk01-h06
description: |
  Provisional Skill: Valve Action Rules Based on Comparison
---

### Provisional Skill: Valve Action Rules Based on Comparison

**Supported Rules:**
- **EQUAL comparison**: When a valve is opened and the left tank level equals the right, the **right tank increases by 1** (e.g., V2: B=C → C+1; V1: A=B → B+1; V3: C=D → D+1).
- **LOW comparison**: When the left tank is lower than the right, the **left tank decreases by 1** and the **right increases by 1** (e.g., V1: A < B → A-1, B+1; V3: C < D → C-1, D+1).

**Applicability:**
- These rules align with the observed trajectory **H06**, where all steps with EQUAL or LOW comparisons followed the described changes. For example:
  - Step 1: V2 (B=C=3 → C+1).
  - Step 5: V1 (A=3 < B=4 → A-1, B+1).
  - Step 6: V3 (C=4 < D=5 → C-1, D+1).

**Unresolved Cases:**
- **HIGH comparison** (left > right) is untested in this trajectory. No evidence confirms whether the left tank would increase or decrease, or if the right tank would change. This remains an open possibility requiring further observation.

**Caveats:**
- The rules are derived from a single trajectory and may not generalize to all scenarios. For instance, the HIGH case could involve different behavior (e.g., left tank decreases, right increases, or both change differently).
