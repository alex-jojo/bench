---
name: state-prediction-tk07-h18
description: |
  Skill: Valve Delta Rules from Trajectory H18 with Delta Application Reuse
---

### Skill: Valve Delta Rules from Trajectory H18

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL** (A = B): `[+1, +1, 0, -1]`  
    *Example:* Initial `[4,4,8,4]` → `[5,5,8,3]` (A/B increase, D decreases).
  - **HIGH** (A > B): `[0, -1, +1, 0]`  
    *Example:* `[7,3,10,3]` → `[7,2,11,3]` (B decreases, C increases).
- **V2 (B-C):**
  - **LOW** (B < C): `[-1, +1, -1, 0]`  
    *Example:* `[7,1,12,3]` → `[6,2,11,3]` (A/B/C adjust, D unchanged).
- **V3 (C-D):**
  - **HIGH** (C > D): `[+1, -1, +1, 0]`  
    *Example:* `[5,5,8,3]` → `[6,4,9,3]` (A/B/C adjust, D unchanged).

**Unresolved Cases:**
- **V1 (LOW A < B):** No observed examples; delta unknown.
- **V2 (EQUAL B = C) or (HIGH B > C):** No observed examples; deltas unknown.
- **V3 (EQUAL C = D) or (LOW C < D):** No observed examples; deltas unknown.

**Key Observations:**
- Deltas apply to **all four tanks** simultaneously, regardless of valve connections.
- Non-connected tanks (e.g., D for V1) may still change based on the valve's rule.
- The trajectory does not confirm whether deltas are deterministic or dependent on other factors (e.g., tank interactions).

**Note:** This skill delegates delta application to the `valve-delta-application` skill, which standardizes the process of applying delta vectors based on comparison cases.

[reuse skill: valve-delta-application | when: valve-comparison-case | provides: delta-apply]
