---
name: state-prediction-tk10-h01
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules from Trajectory H01:**

1. **V3 (C-D Valve):**
   - **EQUAL (C = D):** Apply delta `[+1, +1, 0, -1]` (e.g., step 1: [5,2,6,6] → [6,3,6,5]).
   - **HIGH (C > D):** Apply delta `[0, +1, -1, 0]` (e.g., step 2: [6,3,6,5] → [6,4,5,5]).

2. **V2 (B-C Valve):**
   - **LOW (B < C):** Apply delta `[0, 0, 0, +1]` (e.g., step 3: [6,4,5,5] → [6,4,5,6]).
   - **EQUAL (B = C):** Apply delta `[0, -1, 0, +1]` (e.g., step 5: [7,4,4,7] → [7,3,4,8]).

3. **V1 (A-B Valve):**
   - **HIGH (A > B):** Apply delta `[+1, 0, -1, +1]` (e.g., step 4: [6,4,5,6] → [7,4,4,7]).

**Unresolved Cases:**
- **V1 (A-B Valve):** No observed rules for EQUAL (A=B) or LOW (A < B).
- **V2 (B-C Valve):** No observed rules for HIGH (B > C).
- **V3 (C-D Valve):** No observed rules for LOW (C < D).

**Observations from H01:**
- The trajectory confirms the deltas for the tested valve-comparison cases.
- All changes are applied simultaneously, with levels clamped to ≥0.
- The final goal `[7,3,4,8]` was achieved using these rules, earning a reward of 1.

**Application Guidance:**
Use the above deltas when the corresponding comparison case matches the valve's assigned tanks. Unobserved cases (e.g., V1 in EQUAL) remain untested and require further data.
