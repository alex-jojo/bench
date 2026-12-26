---
name: state-prediction-tk03-h17
description: |
  Skill: Valve Action Effects from Trajectory H17
---

### Skill: Valve Action Effects from Trajectory H17

**Observed Rules:**
- **V1 (A-B):** When **A < B** (LOW), the change vector is `[0, +1, 0, -1]`.  
  *Evidence:* Step 1 of H17: `[2,5,3,8]` → `[2,6,3,7]` (B increases, D decreases).
- **V2 (B-C):** When **B > C** (HIGH), the change vector is `[0, 0, 0, +1]`.  
  *Evidence:* Steps 2–5 of H17: D increases by 1 in all instances of V2 opened during B > C.

**Unresolved Cases:**
- No evidence for **V1** in **EQUAL** (A=B) or **HIGH** (A>B) cases.
- No evidence for **V2** in **EQUAL** (B=C) or **LOW** (B<C) cases.
- No evidence for **V3** (C-D) in any comparison case.

**Constraints:**
- Changes apply to all four tanks simultaneously, with non-negative results.
- Rules derived from H17 are specific to observed comparison cases and valve actions. Other scenarios remain untested.
