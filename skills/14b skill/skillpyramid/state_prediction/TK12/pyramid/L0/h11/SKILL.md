---
name: state-prediction-tk12-h11
description: |
  Skill: Valve Behavior from Trajectory H11
---

```markdown
### Skill: Valve Behavior from Trajectory H11

**Observed Rules:**
1. **V1 (A vs B):**
   - **HIGH (A > B):** A-1, B-0, C+1, D-1 (Observed in step 2 of H11).
   - **EQUAL (A = B):** A-1, B-0, C-0, D-0 (Observed in step 3 of H11).
   - **LOW (A < B):** A-1, B-0, C+1, D-0 (Observed in step 4 of H11).

2. **V3 (C vs D):**
   - **HIGH (C > D):** B+1, C-1, A-0, D-0 (Observed in step 1 of H11).

**Applicability:**
- These rules apply when the specified valve is opened and the comparison between its assigned tanks matches the observed conditions in H11.

**Unresolved Cases:**
- **V3 (C vs D):** No evidence for EQUAL (C = D) or LOW (C < D) cases. These remain untested and could yield different changes.
- **V2 (B vs C):** Not used in H11, so its behavior is entirely untested.

**Note:** The trajectory confirms specific valve behaviors but does not rule out alternative explanations for untested scenarios.
```
