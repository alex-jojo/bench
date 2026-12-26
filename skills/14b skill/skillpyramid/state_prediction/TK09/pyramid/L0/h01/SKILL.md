---
name: state-prediction-tk09-h01
description: |
  Skill: Valve Action Rules from Trajectory H01
---

### Skill: Valve Action Rules from Trajectory H01

**Observed Rules:**
- **V1 (A-B):**
  - **LOW (A < B):** `[0, -1, -1, 0]` (e.g., step 4: A=1, B=2 → B decreases by 1, C decreases by 1).
  - **EQUAL (A = B):** `[0, 0, -1, 0]` (e.g., step 5: A=1, B=1 → C decreases by 1).
- **V2 (B-C):**
  - **EQUAL (B = C):** `[-1, 0, +1, 0]` (e.g., step 1: B=2, C=2 → A decreases by 1, C increases by 1).
  - **LOW (B < C):** `[0, 0, 0, +1]` (e.g., step 3: B=2, C=3 → D increases by 1).
- **V3 (C-D):**
  - **LOW (C < D):** `[-1, 0, 0, +1]` (e.g., step 2: C=3, D=9 → A decreases by 1, D increases by 1).

**Unresolved Cases:**
- Effects of **V1 when HIGH (A > B)**, **V2 when HIGH (B > C)**, and **V3 when EQUAL (C = D)** or **HIGH (C > D)** are untested in this trajectory. No evidence rules them out.

**Applicability:**
- The rules above are supported by trajectory H01. Other scenarios require further testing.
