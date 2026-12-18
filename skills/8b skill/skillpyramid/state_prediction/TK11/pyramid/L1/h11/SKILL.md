---
name: state-prediction-tk11-h11
description: |
  Skill: Valve Rule Inference from Trajectory H11 with Reuse
---

### Skill: Valve Rule Inference from Trajectory H11

[reuse skill: valve-delta-rules | when: valve-comparison-case | provides: delta-vector]

**Unresolved Cases:**
- **V1 HIGH** (A > B): No observed example; potential delta could be [A+1, B-1, 0, 0] (reverse of LOW).
- **V2 HIGH** (B > C) and **EQUAL** (B = C): Untested.
- **V3 LOW** (C < D) and **EQUAL** (C = D): Untested.

**Observations from H11:**
- The trajectory uses V1, V3, V1, V2 in sequence, achieving partial progress but failing to reach the goal [4,5,9,4] within budget 4. The final state [5,3,8,4] indicates possible overuse of steps or incorrect valve choices.

**Note:** The rules are derived from observed cases, but untested scenarios may require further validation.
