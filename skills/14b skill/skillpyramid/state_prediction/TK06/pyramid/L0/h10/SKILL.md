---
name: state-prediction-tk06-h10
description: |
  Skill: Valve Action Rules from Trajectory H10
---

### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
1. **V1 (A-B comparison):**
   - **LOW (A < B):** Apply delta `[-1, 0, 0, 0]` (A decreases by 1).
   - **EQUAL (A = B):** Apply delta `[0, -1, -1, 0]` (B and C decrease by 1).

2. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Apply delta `[1, 0, 0, 0]` (A increases by 1).

**Evidence:**
- Trajectory **H10** confirms these rules:
  - Step 1: V1 on `[6,7,6,6]` (LOW) → `[-1,0,0,0]`.
  - Step 4: V1 on `[7,7,6,6]` (EQUAL) → `[0,-1,-1,0]`.
  - Steps 2 and 3: V3 on `[6,6]` (EQUAL) → `[1,0,0,0]`.

**Unresolved Cases:**
- **V1 (HIGH: A > B)** and **V3 (HIGH/LOW: C ≠ D)** are untested in this trajectory.
- **V2** (B-C comparison) is not used in H10, so its rules remain unknown.

**Applicability:**
- Use the observed rules for V1 (LOW/EQUAL) and V3 (EQUAL) in future tasks. Avoid assuming rules for untested cases (e.g., V1 HIGH, V3 non-EQUAL, or V2).
