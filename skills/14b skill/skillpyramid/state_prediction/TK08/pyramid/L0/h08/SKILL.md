---
name: state-prediction-tk08-h08
description: |
  Skill: Valve Behavior from Trajectory H08
---

### Skill: Valve Behavior from Trajectory H08

**Observed Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** `[0, -1, 0, +1]` (e.g., step 1: A=6, B=10 → A remains, B decreases, D increases).
  - **EQUAL (A = B):** `[1, -1, -1, 0]` (e.g., step 5: A=6, B=6 → A increases, B decreases, C decreases).
  - **HIGH (A > B):** `[0, +1, 0, 0]` (e.g., step 7: A=6, B=5 → B increases, others unchanged).

- **V2 (B-C):**
  - **LOW (B < C):** `[0, -1, 0, 0]` (e.g., steps 3–4: B decreases, others unchanged).

- **V3 (C-D):**
  - **HIGH (C > D):** `[-1, 0, 0, -1]` (e.g., step 6: C remains, D decreases, A decreases).

**Unresolved Cases:**
- **V2 (B-C):** No observed behavior for EQUAL or HIGH comparisons.
- **V3 (C-D):** No observed behavior for LOW or EQUAL comparisons.

**Applicability:**
- The rules above are confirmed by the trajectory H08. For untested cases (e.g., V2 with B=C or B > C), no evidence exists to define their behavior. Alternative explanations (e.g., different delta vectors) remain possible.
