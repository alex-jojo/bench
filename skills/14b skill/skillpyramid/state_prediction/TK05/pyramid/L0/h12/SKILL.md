---
name: state-prediction-tk05-h12
description: |
  Skill: Valve Action Rules from Trajectory H12
---

### Skill: Valve Action Rules from Trajectory H12

**Observed Rules:**
- **V1 (A-B comparison):**
  - **EQUAL (A = B):** `[-1, 0, 0, 0]` (A decreases by 1).
  - **LOW (A < B):** `[-1, 0, +1, 0]` (A decreases by 1, C increases by 1).
- **V2 (B-C comparison):**
  - **HIGH (B > C):** `[0, 0, +1, 0]` (C increases by 1).
- **V3 (C-D comparison):**
  - **LOW (C < D):** `[0, -1, +1, +1]` (B decreases by 1, C and D increase by 1).

**Unresolved Cases:**
- V1's **HIGH (A > B)** case is untested.
- V2's **EQUAL (B = C)** and **LOW (B < C)** cases are untested.
- V3's **EQUAL (C = D)** and **HIGH (C > D)** cases are untested.

**Trajectory Evidence:**
- **H12** confirms the rules for V1 (EQUAL/LOW), V2 (HIGH), and V3 (LOW). No conflicting observations.
- **Untested possibilities** (e.g., V1 HIGH) remain valid until further evidence.
