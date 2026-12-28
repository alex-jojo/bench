---
name: state-prediction-tk12-h11
description: |
  Skill: Valve Rules from Trajectory H11
---

```markdown
### Skill: Valve Rules from Trajectory H11

**Rules Determined:**
- **V1 (A/B):**
  - **HIGH (A > B):** Delta [ -1, 0, +1, -1 ]  
    (Observed in step 1: [6,5,4,4] → [5,5,5,3])
  - **EQUAL (A = B):** Delta [ -1, 0, 0, 0 ]  
    (Observed in step 2: [5,5,5,3] → [4,5,5,3])
  - **LOW (A < B):** Delta [ -1, 0, +1, 0 ]  
    (Observed in step 3: [4,5,5,3] → [3,5,6,3])

- **V3 (C/D):**
  - **HIGH (C > D):** Delta [ 0, +1, -1, 0 ]  
    (Observed in step 0: [6,4,5,4] → [6,5,4,4])

**Unverified Cases:**
- **V2 (B/C):** No steps in trajectory; rules cannot be inferred.
- **V3 (C/D):** Cases for EQUAL or LOW not tested.
- **V1 (A/B):** Other comparison cases (e.g., C/D) not tested.

**Key Observations:**
- Trajectory H11 confirms V1's behavior across all three comparison cases.
- V3's rule for HIGH is confirmed, but other cases remain untested.
- All deltas are applied to all four tanks, not just the assigned ones.
```
