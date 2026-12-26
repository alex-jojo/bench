---
name: state-prediction-tk04-h17
description: |
  Skill: Valve Action Effects from Trajectory H17
---

### Skill: Valve Action Effects from Trajectory H17

**Observed Rules:**
1. **V2 (B-C comparison):**
   - **EQUAL**: Opens when B = C. Adds +1 to B and C.  
     *Example*: H17 Step 1: `[10,2,2,9]` → `[10,3,3,9]` (delta: `[0, +1, +1, 0]`).
   - **HIGH (B > C)**: Opens when B > C. Adds +1 to A, -1 to B, +1 to C.  
     *Example*: H17 Step 5: `[12,4,2,11]` → `[13,3,3,11]` (delta: `[+1, -1, +1, 0]`).

2. **V1 (A-B comparison):**
   - **HIGH (A > B)**: Opens when A > B. Adds +1 to A, -1 to C, +1 to D.  
     *Example*: H17 Step 3: `[10,4,4,9]` → `[11,4,3,10]` (delta: `[+1, 0, -1, +1]`).

**Unresolved Cases:**
- **V1** and **V3** rules for EQUAL/LOW comparisons are untested in this trajectory.
- **V3** (C-D comparison) has no observed actions in H17.

**Conclusion:**  
The observed rules apply to V2 (EQUAL/HIGH) and V1 (HIGH) in H17. Other valve/comparison scenarios remain untested.
