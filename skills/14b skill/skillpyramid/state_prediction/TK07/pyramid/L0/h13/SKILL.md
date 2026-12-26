---
name: state-prediction-tk07-h13
description: |
  Skill: Valve Action Rules from Trajectory H13
---

### Skill: Valve Action Rules from Trajectory H13

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Apply `[0, +1, +1, 0]` (B and C increase by 1).
   - **HIGH (C > D):** Apply `[+1, -1, +1, 0]` (A +1, B -1, C +1).
   - **LOW (C < D):** Unobserved; no evidence.

2. **V2 (B-C comparison):**
   - **HIGH (B > C):** Apply `[0, 0, -1, 0]` (C decreases by 1).
   - **EQUAL/LOW:** Unobserved.

3. **V1 (A-B comparison):**
   - **LOW (A < B):** Apply `[0, -1, 0, 0]` (B decreases by 1).
   - **HIGH/EQUAL:** Unobserved.

**Unresolved Cases:**
- V1 (HIGH/EQUAL), V2 (EQUAL/LOW), V3 (LOW) remain untested in this trajectory. No evidence rules them out, but they cannot be confirmed. 

**Evidence:**
- Trajectory H13 confirms the above rules via steps 1–6. For example, step 1 (V3 EQUAL) and step 4 (V3 HIGH) align with the observed deltas. Step 2 (V2 HIGH) and step 6 (V1 LOW) also match. 

**Applicability:**
- Use these rules for the observed cases. For untested scenarios, assume unknown behavior unless further data is available.
