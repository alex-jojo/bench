---
name: state-prediction-tk06-h14
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Rules:**

1. **V2 (B and C):**
   - **LOW (B < C):** A increases by 1, B stays, C decreases by 1, D increases by 1.
   - **EQUAL (B = C):** A stays, B increases by 1, C increases by 1, D decreases by 2.
   - **HIGH (B > C):** Unobserved, but inferred as A decreases by 1, B stays, C increases by 1, D decreases by 1.

2. **V1 (A and B):**
   - **HIGH (A > B):** A increases by 1, B stays, C decreases by 1, D increases by 1.
   - **EQUAL (A = B):** Unobserved, but inferred as A and B stay, C and D unchanged.
   - **LOW (A < B):** Unobserved, but inferred as A decreases by 1, B stays, C increases by 1, D decreases by 1.

3. **V3 (C and D):**
   - **LOW (C < D):** A stays, B increases by 1, C stays, D decreases by 1.
   - **EQUAL (C = D):** All tanks unchanged.
   - **HIGH (C > D):** Unobserved, but inferred as A stays, B decreases by 1, C stays, D increases by 1.

**Unresolved Cases:**
- **V2 HIGH (B > C):** No observed data; possible effect is A:-1, B:0, C:+1, D:-1.
- **V1 EQUAL (A = B):** No observed data; possible effect is A:0, B:0, C:0, D:0.
- **V1 LOW (A < B):** No observed data; possible effect is A:-1, B:0, C:+1, D:-1.
- **V3 HIGH (C > D):** No observed data; possible effect is A:0, B:-1, C:0, D:+1.

**Evidence:**
- **Trajectory ID H14:** Observed effects for V2 (LOW and EQUAL), V1 (HIGH), and V3 (LOW) are consistent with the derived rules. Unobserved cases (e.g., V2 HIGH, V1 EQUAL, V3 HIGH) are inferred based on symmetry and the problem's fixed change structure.
- **Contradictions:** V3's LOW effect sometimes results in no changes (e.g., step 4), which may indicate an untested condition or a possible error in the inferred rules. However, the observed data for V3 LOW (step 1) supports the rule, while other instances may depend on additional factors not captured in the trajectory.
```
