---
name: state-prediction-tk05-h03
description: |
  Observed Valve Behavior Rules (Trajectory H03)
---

```markdown
# Observed Valve Behavior Rules (Trajectory H03)

**Supported Rules:**
1. **V1 (A-B)**: When A < B (LOW), the change vector is `[-1, 0, +1, 0]` (A↓1, B=, C↑1, D=).
2. **V2 (B-C)**: When B < C (LOW), the change vector is `[+1, 0, +1, 0]` (A↑1, B=, C↑1, D=).
3. **V3 (C-D)**: When C < D (LOW), the change vector is `[0, -1, +1, +1]` (A=, B↓1, C↑1, D↑1).

**Applicability:**  
These rules are confirmed by the observed steps in trajectory H03 for the LOW comparison cases of each valve.

**Unresolved Cases:**  
No evidence exists for HIGH (left > right) or EQUAL (left = right) comparisons for any valve in this trajectory. These cases remain untested and cannot be generalized from this data alone.
```
