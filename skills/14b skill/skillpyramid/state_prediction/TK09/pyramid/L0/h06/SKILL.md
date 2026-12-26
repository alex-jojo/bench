---
name: state-prediction-tk09-h06
description: |
  Skill: Valve Action Outcomes from Trajectory H06
---

### Skill: Valve Action Outcomes from Trajectory H06

**Supported Rules:**
1. **V2 (B-C comparison):**
   - **EQUAL (B = C):** `[A-1, B0, C+1, D0]` (Observed in step 1).
   - **LOW (B < C):** `[A0, B0, C0, D+1]` (Observed in steps 3 and 5).

2. **V3 (C-D comparison):**
   - **HIGH (C > D):** `[A0, B0, C+1, D0]` (Observed in step 2).

3. **V1 (A-B comparison):**
   - **LOW (A < B):** `[A0, B-1, C-1, D0]` (Observed in step 4).

**Unresolved Cases:**
- **V2:** No evidence for **HIGH (B > C)**.
- **V3:** No evidence for **EQUAL (C = D)** or **LOW (C < D)**.
- **V1:** No evidence for **EQUAL (A = B)** or **HIGH (A > B)**.

**Trajectory Evidence:**
- Confirms specific delta patterns for tested comparison cases.
- Does not rule out alternative explanations for untested cases (e.g., V2 in HIGH, V3 in EQUAL/LOW, V1 in EQUAL/HIGH).
