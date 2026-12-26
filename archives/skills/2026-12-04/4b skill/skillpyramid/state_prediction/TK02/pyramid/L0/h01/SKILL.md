---
name: state-prediction-tk02-h01
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
### Skill: Valve Effects Based on Tank Comparisons

**Rules:**
- **V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B remains the same.
  - **EQUAL (A = B):** A increases by 1, B remains the same.
  - **LOW (A < B):** B increases by 1, A remains the same.

- **V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C remains the same.
  - **EQUAL (B = C):** C increases by 1, B remains the same (untested).
  - **LOW (B < C):** B increases by 1, C remains the same.

- **V3 (C and D):**
  - **HIGH (C > D):** C increases by 1, D remains the same.
  - **EQUAL (C = D):** C increases by 1, D remains the same.
  - **LOW (C < D):** C decreases by 1, D remains the same.

**Observations:**
- The trajectory confirms that **V1** and **V3** effects align with their comparison-based rules. For **V2**, the **EQUAL** case is untested (no data in the trajectory).
- **V2**'s **EQUAL** case is untested, but the evidence rules out **V2** having a different effect (e.g., C decreases) in this scenario.

**Unresolved Cases:**
- **V2** with **EQUAL (B = C)**: No observed data to confirm its effect. Possible outcomes include C increasing or other changes.
- **V2** with **EQUAL** may have an effect not yet tested, but the current evidence does not rule it out.
```
