---
name: state-prediction-tk03-h14
description: |
  Skill: Valve Effects Inferred from Trajectory H14
---

```markdown
### Skill: Valve Effects Inferred from Trajectory H14

**Rules Established:**
1. **V1 (A, B):** When comparison is **HIGH** (B > A), **B increases by +1**, **A remains unchanged**.  
   - **Applicable in:** Step 3 (before [1,9,2,3], after [1,10,2,2]).  
   - **Unverified:** No evidence for other comparisons (EQUAL, LOW).

2. **V2 (B, C):** When comparison is **HIGH** (B > C), **D increases by +1**, **B and C remain unchanged**.  
   - **Applicable in:** Step 1 (before [2,9,3,2], after [2,9,3,3]).  
   - **Unverified:** No evidence for other comparisons (EQUAL, LOW).  
   - **Conflict:** Contradicts valve assignment (V2 should affect B/C, not D).

3. **V3 (C, D):** When comparison is **EQUAL** or **LOW** (C ≤ D), **C decreases by -1**, **D remains unchanged**.  
   - **Applicable in:** Steps 2, 4, 5 (before [2,9,3,3], after [1,9,2,3]; before [1,10,2,2], after [0,10,1,2]; before [0,11,1,2], after [0,11,0,2]).  
   - **Unverified:** No evidence for **HIGH** (C > D) comparison.

**Unresolved Cases:**
- **V2's effect:** The only step with V2 involves a **HIGH** comparison, but the change is to **D**, not B/C. This contradicts the valve assignment.  
- **V3's effect for HIGH:** No step with V3 and **HIGH** comparison to infer changes.  
- **V1's effect for EQUAL/LOW:** No steps with V1 in non-HIGH comparisons to confirm other behaviors.

**Tested Possibility:**  
- V3's effect for **EQUAL**/**LOW** is confirmed (C-1, D-0).  
- V1's effect for **HIGH** is confirmed (B+1, A-0).  
- V2's effect for **HIGH** is inconsistent with assignment (D+1 instead of B/C changes).

**Unverified Possibility:**  
- V2's effect for **EQUAL**/**LOW** (if any) remains unknown.  
- V3's effect for **HIGH** (C > D) is untested.  
- V1's effect for **EQUAL**/**LOW** is unverified.
```
