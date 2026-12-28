---
name: state-prediction-tk06-h13
description: |
  Skill: Valve Delta Rules from Trajectory H13
---

```markdown
### Skill: Valve Delta Rules from Trajectory H13

**Rules Derived:**
- **V2**:
  - **LOW** (B < C): `[1, 0, -1, -1]` (from step 1)
  - **EQUAL** (B = C): `[1, 0, 0, 0]` (from step 3)
  - **HIGH** (B > C): `[0, 0, +1, -1]` (from step 5)
- **V3**:
  - **LOW** (C < D): `[0, +1, 0, -1]` (from step 4)
- **V1**:
  - **HIGH** (A > B): `[1, 0, -1, +1]` (from step 2), but **conflict** in step 6 where delta is `[1, 0, 0, 0]` (implying inconsistent rules for V1 in HIGH case).

**Unresolved Cases:**
- **V1** in HIGH case: Two conflicting delta vectors `[1, 0, -1, +1]` (step 2) vs `[1, 0, 0, 0]` (step 6) suggest either a rule error or an unaccounted variable in the problem setup.

**Supported Rules:**
- V2 and V3 rules are consistent across steps.
- V1's HIGH case delta is ambiguous, requiring further evidence to resolve.

**Trajectory IDs:**
- H13: Steps 1, 2, 3, 4, 5, 6 confirm V2, V3, and V1 rules, with V1's inconsistency noted.
```
