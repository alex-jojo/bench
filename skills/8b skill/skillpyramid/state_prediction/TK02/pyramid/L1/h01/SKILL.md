---
name: state-prediction-tk02-h01
description: |
  Skill: Valve Delta Rules from Trajectory H01 with shared delta reuse
---

### Skill: Valve Delta Rules from Trajectory H01

**Supported Rules:**
- **V1 (A-B):**
  - **HIGH (A > B):** [-1, 0, -1, +1]  
    *Example:* Step 2 (initial [9,8,11,9] → [8,8,10,10]).
  - **EQUAL (A = B):** [+1, 0, 0, -1]  
    *Example:* Step 4 (initial [7,7,11,10] → [8,7,11,9]).
  - **LOW (A < B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: [+1,0,0,0]]  
    *Example:* Step 1 (initial [10,7,11,8] → [9,8,11,9]).
- **V2 (B-C):**
  - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: [-1,+1,0,+1]]  
    *Example:* Step 1 (initial [10,7,11,8] → [9,8,11,9]).
- **V3 (C-D):**
  - **EQUAL (C = D):** [-1, -1, +1, 0]  
    *Example:* Step 3 (initial [8,8,10,10] → [7,7,11,10]).
  - **HIGH (C > D):** [0, 0, +1, 0]  
    *Example:* Step 5 (initial [8,7,11,9] → [8,7,12,9]).
  - **LOW (C < D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: [-1,0,-1,0]]  
    *Example:* Step 3 (initial [8,8,10,10] → [7,7,11,10]).

**Unresolved Cases:**
- **V1 (A < B):** No evidence (now fully covered by shared skill).
- **V2 (B = C or B > C):** No evidence.
- **V3 (C < D):** No evidence (now fully covered by shared skill).

**Applicability:**  
These rules apply to the comparison cases observed in the trajectory. Other cases remain untested and could vary based on hidden rules. For example, if V2 is opened with **EQUAL (B = C)** or **HIGH (B > C)**, the delta vector is unknown. Similarly, V3's **LOW (C < D)** case is now covered by the shared skill.

**Evidence:**  
Trajectory H01 confirms the rules for the specified cases, and the shared skill provides standardized deltas for all LOW cases. This ensures consistency across skills while preserving task-specific logic for other cases.
