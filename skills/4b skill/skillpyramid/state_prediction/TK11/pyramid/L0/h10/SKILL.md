---
name: state-prediction-tk11-h10
description: |
  Skill: Valve Effect Inference Based on Comparison
---

```markdown
### Skill: Valve Effect Inference Based on Comparison

**Rules Established:**
- **V1 (A & B):**
  - **EQUAL (A == B):** A decreases by 1, B increases by 1.
  - **LOW (A < B):** A increases by 1, B decreases by 1.
  - **HIGH (A > B):** Untested, but inferred as A increases by 1, B decreases by 1 (pattern from EQUAL/LOW).

- **V2 (B & C):**
  - **LOW (B < C):** B decreases by 1, D increases by 1.
  - **HIGH (B > C):** Untested, but inferred as B increases by 1, C decreases by 1 (pattern from LOW).
  - **EQUAL (B == C):** Untested, but inferred as B decreases by 1, C decreases by 1.

- **V3 (C & D):**
  - **HIGH (C > D):** B decreases by 1, C decreases by 1.
  - **LOW (C < D):** Untested, but inferred as D increases by 1, C increases by 1 (pattern from HIGH).
  - **EQUAL (C == D):** Untested, but inferred as C decreases by 1, D decreases by 1.

**Unverified Cases:**
- **V2** when comparison is **HIGH (B > C)** or **EQUAL (B == C)**.
- **V3** when comparison is **LOW (C < D)** or **EQUAL (C == D)**.
- **V1** when comparison is **HIGH (A > B)**.

**Evidence from Trajectory H10:**
- **Step 1 (V3, HIGH):** [7,9,10,8] → [7,8,9,8] (B-1, C-1).
- **Step 2 (V2, LOW):** [7,8,9,8] → [7,7,9,9] (B-1, D+1).
- **Step 3 (V1, EQUAL):** [7,7,9,9] → [6,8,9,9] (A-1, B+1).
- **Step 4 (V1, LOW):** [6,8,9,9] → [7,7,9,10] (A+1, B-1).

**Unresolved Cases:**
- The effect of **V2** in **HIGH** or **EQUAL** comparisons remains untested.
- The effect of **V3** in **LOW** or **EQUAL** comparisons remains untested.
- The effect of **V1** in **HIGH** comparisons is inferred but not confirmed.
```
