---
name: state-prediction-tk01-h10
description: |
  Skill: Valve Action Rules from Trajectory H10
---

### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
1. **V1 (A & B):**
   - **EQUAL (A = B):** `[0, +1, 0, 0]` (e.g., Step 2: B increases by 1).
   - **LOW (A < B):** `[-1, +1, -1, 0]` (e.g., Step 3: A decreases, B increases, C decreases).

2. **V2 (B & C):**
   - **HIGH (B > C):** `[0, +1, 0, +1]` (e.g., Steps 5–6: B and D increase by 1).

3. **V3 (C & D):**
   - **EQUAL (C = D):** `[0, 0, 0, +1]` (e.g., Step 1: D increases by 1).
   - **LOW (C < D):** `[-1, 0, -1, +1]` (e.g., Step 4: C decreases, D increases).

**Unresolved Cases:**
- **V1 HIGH (A > B):** No evidence; behavior unknown.
- **V2 EQUAL/LOW (B = C or B < C):** No evidence; behavior unknown.
- **V3 HIGH (C > D):** No evidence; behavior unknown.

**Evidence Basis:**
- Trajectory H10 confirms the deltas above for observed comparison cases.
- Other scenarios (e.g., V1 HIGH) remain untested and cannot be ruled out.
