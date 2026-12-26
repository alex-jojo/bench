---
name: state-prediction-q06-h08
description: |
  Provisional Skill for Instance Q06
---

```markdown
### Provisional Skill for Instance Q06

**Observed Rules for Key Actions:**

- **K1 (G):**
  - **BOTH_LEFT**: Swap positions 2 ↔ 6 (observed in H08 step 1).
  - **SPLIT**: Swap positions 4 ↔ 6 (observed in H08 step 4).
  - **BOTH_RIGHT**: Swap positions 1 ↔ 3 (observed in H08 step 6).

- **K2 (B):**
  - **BOTH_RIGHT**: Swap positions 2 ↔ 6 (observed in H08 step 3).

- **K3 (R):**
  - **SPLIT**: Swap positions 2 ↔ 6 (observed in H08 step 2).
  - **BOTH_LEFT**: Swap positions 1 ↔ 5 (observed in H08 step 5).

**Applicability:**
- These rules apply when the color cards for the pressed key are in the specified branch (BOTH_LEFT, SPLIT, BOTH_RIGHT).
- **Unconfirmed Cases**: No evidence for K2 (B) in BOTH_LEFT or K3 (R) in BOTH_RIGHT. These remain untested.

**Evidence:**
- Trajectory H08 steps 1–6 confirm the above rules.
- Failed attempts (e.g., not reaching the goal) do not invalidate individual steps; they reflect incomplete application of the rules.
```
