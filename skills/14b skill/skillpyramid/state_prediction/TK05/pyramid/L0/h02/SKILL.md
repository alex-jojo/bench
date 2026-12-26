---
name: state-prediction-tk05-h02
description: |
  Skill: Valve Action Rules from Trajectory H02
---

### Skill: Valve Action Rules from Trajectory H02

**Supported Rules:**
- **V3 (C-D comparison):**
  - **LOW (C < D):** `[0, -1, +1, +1]` (e.g., step 1: [6,4,2,4] → [6,3,3,5]).
  - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., step 3: [5,3,4,4] → [5,3,4,5]).
  - **HIGH (C > D):** `[0, -1, 0, -1]` (e.g., step 6: [7,3,6,5] → [7,2,6,4]).

- **V2 (B-C comparison):**
  - **EQUAL (B = C):** `[-1, 0, +1, -1]` (e.g., step 2: [6,3,3,5] → [5,3,4,4]).
  - **LOW (B < C):** `[+1, 0, +1, 0]` (e.g., steps 4–5: [5,3,4,5] → [6,3,5,5]).

**Unresolved Cases:**
- **V2 (B > C):** No evidence in this trajectory. The HIGH case for V2 remains untested.
- **V1 (A-B comparison):** Not used in this trajectory. Rules for V1 are entirely untested.

**Observations from H02:**
- V3’s rules are fully validated across all comparison cases (LOW, EQUAL, HIGH).
- V2’s rules are partially validated (EQUAL, LOW), but not HIGH.
- All changes are applied simultaneously, with levels clamped at 0 if negative.
