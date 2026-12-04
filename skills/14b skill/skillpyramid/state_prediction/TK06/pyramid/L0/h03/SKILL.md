---
name: state-prediction-tk06-h03
description: |
  Provisional Skill: Valve Action Patterns from Trajectory H03
---

```markdown
### Provisional Skill: Valve Action Patterns from Trajectory H03

**Supported Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C=D):** Increases A by 1 (observed in steps 1, 2, 5).
   - **HIGH (C>D):** Increases B by 1, decreases C by 1, increases D by 1 (observed in step 7).
   - **LOW (C<D):** Untested.

2. **V1 (A-B comparison):**
   - **LOW (A<B):** Decreases A by 1 (observed in steps 3, 4).
   - **EQUAL (A=B):** Untested.
   - **HIGH (A>B):** Untested.

3. **V2 (B-C comparison):**
   - **HIGH (B>C):** No changes (observed in step 6).
   - **EQUAL (B=C):** Untested.
   - **LOW (B<C):** Untested.

**Unresolved Cases:**  
Other comparison outcomes for each valve (e.g., V3 when C<D, V1 when A=B, V2 when B=C) remain untested. The evidence rules out no possibilities beyond what is directly observed.

**Applicability:**  
These rules apply to the specific comparison cases observed in trajectory H03. Alternative explanations for untested cases are preserved.
```
