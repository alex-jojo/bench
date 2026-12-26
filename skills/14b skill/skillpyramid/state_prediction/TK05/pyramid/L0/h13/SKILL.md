---
name: state-prediction-tk05-h13
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Supported Rules:**
- **V1 (A-B):** When A < B (LOW), apply delta `[-1, 0, +1, 0]` (observed in H13 step 1).
- **V2 (B-C):** When B < C (LOW), apply delta `[1, 0, +1, 0]` (observed in H13 steps 2 and 4).
- **V3 (C-D):** When C > D (HIGH), apply delta `[0, -1, 0, -1]` (observed in H13 steps 3 and 5).

**Applicability:**
- These rules apply **only** when the comparison case matches the observed conditions (e.g., V1 LOW, V2 LOW, V3 HIGH).
- All changes are applied **simultaneously** to all four tanks, clamped at zero if negative.

**Unresolved Cases:**
- No evidence exists for other comparison cases (e.g., V1 HIGH/EQUAL, V2 HIGH/EQUAL, V3 LOW). These remain **untested** and cannot be generalized from this trajectory.

**Trajectory Evidence:**
- **H13** confirms the above rules for the observed comparison cases. Other possibilities (e.g., V2 HIGH) are not ruled out but lack supporting data.
