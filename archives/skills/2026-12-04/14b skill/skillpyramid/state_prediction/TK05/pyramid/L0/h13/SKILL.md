---
name: state-prediction-tk05-h13
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Action Effects Based on Tank Comparisons

**Supported Rules:**
- **V1 (A & B):** If A is **LOW** compared to B (A < B), then:
  - A decreases by 1 (A-1)
  - C increases by 1 (C+1)
  - B and D remain unchanged.
  - *Observed in trajectory H13 step 1.*

- **V2 (B & C):** If B is **LOW** compared to C (B < C), then:
  - A increases by 1 (A+1)
  - C increases by 1 (C+1)
  - B and D remain unchanged.
  - *Observed in trajectory H13 steps 2 and 3.*

- **V3 (C & D):** If C is **HIGH** compared to D (C > D), then:
  - B decreases by 1 (B-1)
  - D decreases by 1 (D-1)
  - A and C remain unchanged.
  - *Observed in trajectory H13 steps 4 and 6.*

**Unresolved Cases:**
- The effects of **EQUAL** or **HIGH** comparisons for V1 and V2, and **LOW** comparisons for V3 are **untested** in this trajectory. No evidence rules them out.
- No observations confirm whether changes are deterministic or context-dependent beyond the tested cases.

**Applicability:**
- These rules apply to the specific comparison states observed in trajectory H13. Future actions should verify untested scenarios (e.g., V1 when A ≥ B, V3 when C ≤ D).
```
