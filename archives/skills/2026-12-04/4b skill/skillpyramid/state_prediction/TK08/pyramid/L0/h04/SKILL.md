---
name: state-prediction-tk08-h04
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Supported Rules:**
1. **V1 (A-B):** When comparison is **LOW** (A < B), **B decreases by 1**, **D increases by 1**.
2. **V2 (B-C):** When comparison is **HIGH** (B > C), **B increases by 1**, **C decreases by 1**.
3. **V3 (C-D):** When comparison is **LOW** (C < D), **C decreases by 1**, **D increases by 1**.

**Applicability:**
- These rules are derived from trajectory steps where the valve's comparison and resulting changes are explicitly recorded (e.g., V1 in step 1, V2 in step 2, V3 in step 4).
- The rules apply to the specific comparison cases observed in the data.

**Unresolved Cases:**
- **V1** with **HIGH** (A > B) or **EQUAL** (A = B) comparisons.
- **V2** with **EQUAL** (B = C) or **LOW** (B < C) comparisons.
- **V3** with **HIGH** (C > D) or **EQUAL** (C = D) comparisons.

**Notes:**
- The observed changes for V1 and V3 in **LOW** comparisons consistently affect the paired tank and the tank adjacent to the valve (D for V1, D for V3). 
- The **V2** rule for **HIGH** comparisons aligns with step 2 but conflicts with step 5 (no change), suggesting potential edge cases or clamping rules not captured in the data.
- The skill assumes fixed four-tank changes per comparison, as per the problem's constraints, but unresolved cases require further data.
```
