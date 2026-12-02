---
name: state-prediction-tk12-h05
description: |
  Skill Output
---

```markdown
### Skill Output

**Rules Established:**

1. **Valve V1 (A and B):**
   - **Comparison HIGH (A > B):** A decreases by 1, B remains same; C increases by 1, D decreases by 1.
   - **Comparison EQUAL (A == B):** A decreases by 1, B remains same; C and D remain unchanged.
   - **Comparison LOW (A < B):** Unverified (no data in trajectory).

2. **Valve V3 (C and D):**
   - **Comparison EQUAL (C == D):** C increases by 1, D remains same; A and B remain unchanged.
   - **Comparison HIGH (C > D):** C decreases by 1, D remains same; A and B remain unchanged.
   - **Comparison LOW (C < D):** Unverified (no data in trajectory).

**Applicability:**
- V1's effects are confirmed for HIGH and EQUAL comparisons in trajectory H05.
- V3's effects are confirmed for EQUAL and HIGH comparisons in trajectory H05.
- V2 (B and C) is not used in the trajectory, so its rules remain undefined.

**Unresolved Cases:**
- The effect of V1 when the comparison is LOW (A < B) is untested.
- The effect of V3 when the comparison is LOW (C < D) is untested.

**Trajectory Evidence:**
- **H05 Steps:**
  - Step 1: V3 (EQUAL) → C+1, D unchanged.
  - Step 2: V3 (HIGH) → C-1, D unchanged.
  - Step 3: V1 (HIGH) → A-1, C+1, D-1.
  - Step 4: V1 (EQUAL) → A-1, others unchanged.

**Note:** The skill is based on the provided trajectory. Unverified cases may require further data to confirm.
```
