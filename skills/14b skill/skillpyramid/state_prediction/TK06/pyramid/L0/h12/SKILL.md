---
name: state-prediction-tk06-h12
description: |
  Skill: Valve Action and Level Change Rules
---

### Skill: Valve Action and Level Change Rules

**Observed Rules from Trajectory H12:**
1. **V3 (C-D comparison):**
   - **LOW (C < D):** `[0, +1, 0, -1]` (B increases, D decreases).
   - **EQUAL (C = D):** `[0, 0, 0, 0]` (no change).

2. **V2 (B-C comparison):**
   - **EQUAL (B = C):** `[+1, 0, 0, 0]` (A increases).

3. **V1 (A-B comparison):**
   - **LOW (A < B):** `[-1, 0, 0, 0]` (A decreases).

**Applicability:**
- These deltas apply when the specified valve is opened and the comparison case matches the observed state.
- **Untested Cases:** Rules for other comparison cases (e.g., V1 in HIGH, V2 in HIGH/LOW, V3 in HIGH) are not validated here.

**Unresolved Cases:**
- No evidence for valve actions in other comparison scenarios (e.g., V1 when A > B or A = B).
- No data on how valves behave when their assigned tanks are in HIGH or unequal states.

**Cited Trajectory:** H12 (steps 1–5).  
**Supported Rule:** Valve-specific delta vectors depend on the comparison case of their assigned tanks.
