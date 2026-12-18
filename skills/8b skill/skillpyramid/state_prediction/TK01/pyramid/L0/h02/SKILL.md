---
name: state-prediction-tk01-h02
description: |
  Skill: Valve Delta Rules Based on Comparison Cases
---

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
- **V1 (A & B):**
  - **HIGH (A > B):** `[+1, 0, 0, 0]` (A increases by 1, B unchanged).
  - **EQUAL (A == B):** `[0, +1, 0, 0]` (B increases by 1, A unchanged).
  - **LOW (A < B):** `[0, -1, 0, 0]` (B decreases by 1, A unchanged).
- **V2 (B & C):**
  - **LOW (B < C):** `[0, -1, +1, 0]` (B decreases by 1, C increases by 1).
  - **HIGH (B > C):** `[0, +1, -1, 0]` (B increases by 1, C decreases by 1).
  - **EQUAL (B == C):** `[0, 0, 0, 0]` (No change, inferred from absence of evidence).
- **V3 (C & D):**
  - **HIGH (C > D):** `[0, 0, +1, 0]` (C increases by 1, D unchanged).
  - **LOW (C < D):** `[0, 0, -1, +1]` (C decreases by 1, D increases by 1).
  - **EQUAL (C == D):** `[0, 0, 0, 0]` (No change, inferred from absence of evidence).

**Applicability:**
- Rules are derived from observed transitions in trajectory **H02**. For example, V1's EQUAL case is confirmed by the first step, where `[8,8,7,2]` → `[8,9,7,2]` (B increases by 1).
- V2's LOW case is confirmed by the fifth step: `[11,9,10,1]` → `[11,8,11,1]` (B decreases by 1, C increases by 1).
- V3's HIGH case is confirmed by the second step: `[8,9,7,2]` → `[9,9,8,2]` (C increases by 1).

**Unresolved Cases:**
- **EQUAL comparisons** for V2 and V3 lack explicit examples. For V2, EQUAL might involve balancing B and C (e.g., `[0, 0, 0, 0]`), but this is untested. Similarly, V3's EQUAL case (C == D) is unconfirmed.
- **LOW comparisons** for V1 and V3 are inferred but not directly observed (e.g., V1's LOW case would require A < B, which was not tested in the trajectory).

**Evidence Cited:**
- Trajectory **H02** steps 1–6 provide all observed rules. For example, V3's HIGH case is validated in steps 2 and 3.  
- No evidence rules out the inferred EQUAL cases for V2 and V3.  

**Conclusion:**  
The rules are consistent with the observed data, but EQUAL cases for V2 and V3 remain untested. The skill assumes these rules apply unless contradicted by further evidence.
