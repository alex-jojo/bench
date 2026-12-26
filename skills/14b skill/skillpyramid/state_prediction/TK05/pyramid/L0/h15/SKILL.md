---
name: state-prediction-tk05-h15
description: |
  Skill: Valve Action Rules from Trajectory H15
---

### Skill: Valve Action Rules from Trajectory H15

**Supported Rules:**
- **V1 (A-B)**: If **A > B (HIGH)**, apply `[-1, +1, 0, +1]` (observed in step 1).
- **V2 (B-C)**:
  - If **B > C (HIGH)**, apply `[0, 0, +1, 0]` (observed in step 2).
  - If **B < C (LOW)**, apply `[+1, 0, +1, 0]` (observed in step 6).
- **V3 (C-D)**: If **C < D (LOW)**, apply `[0, -1, +1, +1]` (observed in steps 3–5, 8).

**Unresolved Cases:**
- **EQUAL comparisons** (e.g., A = B, B = C, C = D) are **not tested** in this trajectory. No evidence rules them out.

**Applicability:**
- These rules apply when the specified valve is opened **exactly once**, with the observed comparison case. All changes are applied **simultaneously** to the four tanks, with levels clamped at 0 if negative.

**Cited Evidence:**
- Trajectory H15 (steps 1–8) confirms the deltas for HIGH/LOW cases but **does not test EQUAL cases**.
