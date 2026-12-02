---
name: state-prediction-tk11-h17
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
- **V1 (A, B):**
  - **HIGH (B > A):** A +1, B -1.
  - **EQUAL (A = B):** A -1, B +1.
- **V2 (B, C):**
  - **HIGH (B > C):** D -1.
  - **LOW (B < C):** D +1.
  - **EQUAL (B = C):** D remains unchanged.
- **V3 (C, D):**
  - **LOW (C < D):** B +1.
  - **HIGH (C > D):** B -1.
  - **EQUAL (C = D):** B remains unchanged.

**Applicability:**
- **V1** effects are validated in steps 4 and 5 (trajectory H17).
- **V2** effect on D is inferred from step 2 (trajectory H17).
- **V3** effect on B is inferred from steps 1 and 3 (trajectory H17).

**Unresolved Cases:**
- **V2** and **V3** effects on tanks not in their assigned pairs (e.g., D for V2, B for V3) are not explicitly defined in the problem statement but are inferred from the trajectory data.
- The rules for **V2** and **V3** may not align with the problem's stated valve assignments, suggesting potential inconsistencies in the trajectory's observed outcomes.

**Evidence:**
- **Trajectory H17** steps 1-5 demonstrate the inferred effects, though they contradict the problem's valve assignment constraints.
- The skill is derived from the observed changes in the trajectory, even if they deviate from the problem's explicit rules.
```
