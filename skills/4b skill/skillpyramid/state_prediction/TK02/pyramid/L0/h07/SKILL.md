---
name: state-prediction-tk02-h07
description: |
  **Skill Output:**
---

**Skill Output:**

Based on trajectory **H07**, the rules for valve actions are derived as follows:

1. **V1 (A-B):**
   - **EQUAL (A = B):** Delta = `[+1, 0, 0, -1]` (A increases by 1, D decreases by 1).
   - **HIGH (A > B):** Delta = `[-1, 0, 0, +1]` (A decreases by 1, D increases by 1).

2. **V2 (B-C):**
   - **HIGH (B > C):** Delta = `[-1, 0, 0, 0]` (A decreases by 1).

3. **V3 (C-D):**
   - **LOW (C < D):** Delta = `[-1, 0, -1, 0]` (A and C decrease by 1).

**Unresolved Cases:**
- **V2** (EQUAL or LOW): No evidence in the trajectory to determine deltas.
- **V3** (EQUAL or HIGH): No evidence to determine deltas.
- **V1** (LOW): No evidence (only EQUAL and HIGH tested).

**Evidence Rules:**
- The trajectory confirms that **V1** and **V2** have specific deltas for their tested cases. **V3**’s delta for LOW is confirmed. Other cases remain untested and cannot be generalized.

**Trajectory ID:** H07  
**Observations:** The steps align with the derived rules for tested cases, but untested scenarios (e.g., V2 EQUAL, V3 EQUAL/HIGH) require further data.
