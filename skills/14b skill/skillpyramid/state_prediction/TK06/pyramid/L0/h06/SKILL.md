---
name: state-prediction-tk06-h06
description: |
  Skill: Valve Action Effects from Trajectory H06
---

```markdown
### Skill: Valve Action Effects from Trajectory H06

**Observed Rules:**
1. **V1 (A-B Valve):**
   - **EQUAL (A = B):** Applies `[0, -1, -1, 0]` (B and C decrease by 1).
   - **HIGH (A > B):** Applies `[1, 0, -1, +1]` (A and D increase by 1, C decreases by 1).
2. **V2 (B-C Valve):**
   - **HIGH (B > C):** Applies `[0, 0, +1, -1]` (C increases by 1, D decreases by 1).
   - **EQUAL (B = C):** Applies `[1, 0, 0, 0]` (A increases by 1).

**Applicability:**
- These rules were confirmed in **trajectory H06** through observed transitions (e.g., steps 1–5). For example, opening **V1** when A = B (step 1) and **V2** when B > C (step 2) produced the recorded deltas.

**Unresolved Cases:**
- **V3 (C-D Valve):** Not tested in this trajectory; its rules remain unknown.
- **Other comparison cases for V1/V2** (e.g., V1 when B > A, V2 when C > B) are untested and cannot be inferred from this data alone.

**Note:** A single trajectory provides evidence for these specific conditions but does not establish universal rules. Alternative explanations for unobserved cases are possible.
```
