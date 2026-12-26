---
name: state-prediction-tk07-h01
description: |
  Skill: Valve Action Rules from Trajectory H01
---

### Skill: Valve Action Rules from Trajectory H01

**Supported Rules:**

- **V1 (A-B):**
  - **HIGH (A > B):** Apply `[0, -1, +1, 0]` (observed in Step 3 of H01).
  - **EQUAL (A = B):** Apply `[+1, +1, 0, -1]` (observed in Step 5 of H01).

- **V2 (B-C):**
  - **EQUAL (B = C):** Apply `[-1, 0, 0, +1]` (observed in Step 1 of H01).
  - **LOW (B < C):** Apply `[-1, +1, -1, 0]` (observed in Step 4 of H01).

- **V3 (C-D):**
  - **LOW (C < D):** Apply `[0, -1, 0, 0]` (observed in Step 2 of H01).

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **LOW (A < B)**.
- **V2 (B-C):** No evidence for **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **HIGH (C > D)** or **EQUAL (C = D)**.

**Applicability:**
These rules apply to the observed comparison cases in H01. Other cases require further testing. The trajectory confirms the effects of the tested conditions but does not rule out alternative explanations for untested scenarios.
