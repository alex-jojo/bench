---
name: state-prediction-tk03-h04
description: |
  **Skill: Valve Effects Based on Tank Comparisons**
---

```markdown
**Skill: Valve Effects Based on Tank Comparisons**

**Rules:**
- **V1 (A, B):** When A > B (HIGH), A increases by 1, B remains unchanged.
- **V2 (B, C):** When B > C (HIGH), D increases by 1; B and C remain unchanged.
- **V3 (C, D):** When C < D (LOW), C increases by 1; D remains unchanged.

**Applicability:**
- V1's effect is determined by A vs B comparison, affecting only A.
- V2's effect is determined by B vs C comparison, affecting only D.
- V3's effect is determined by C vs D comparison, affecting only C.

**Unresolved Cases:**
- V2's effect (changing D) contradicts the valve assignment (B and C). This suggests an inconsistency in the data or valve behavior not aligned with the problem's stated rules.
- The final goal [11,9,7,9] is achieved through steps involving V3 (C increases) and V2 (D increases), but the exact mechanism for V2's effect remains ambiguous.

**Evidence:**
- Trajectory ID H04 confirms V1's effect on A when A > B.
- Trajectory ID H04 shows V2's effect on D when B > C.
- Trajectory ID H04 confirms V3's effect on C when C < D.
```
