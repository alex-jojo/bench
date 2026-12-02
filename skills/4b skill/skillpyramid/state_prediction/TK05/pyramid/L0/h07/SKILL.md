---
name: state-prediction-tk05-h07
description: |
  Skill: Valve Effects Based on Comparison
---

```markdown
### Skill: Valve Effects Based on Comparison

**Rules Established:**
- **V1 (A, B):**
  - **HIGH (A > B):** A decreases by 1, B increases by 1.
  - **LOW (A < B):** A decreases by 1, B remains unchanged.
- **V2 (B, C):**
  - **LOW (B < C):** B increases by 1, C increases by 1.
- **V3 (C, D):**
  - **LOW (C < D):** C increases by 1, D increases by 1.

**Unverified Cases:**
- **V1 (EQUAL):** No observed data; possible effects untested.
- **V2 (HIGH, EQUAL):** No observed data; possible effects untested.
- **V3 (HIGH, EQUAL):** No observed data; possible effects untested.

**Evidence Rules Out:**
- **V1 (LOW):** No effect of increasing B by 1 (observed only A-1, B-0).
- **V2 (HIGH):** No observed data to confirm or deny effects.
- **V3 (HIGH):** No observed data to confirm or deny effects.

**Unresolved Cases:**
- The effect of valves in EQUAL comparisons remains untested and requires further data.
- The effect of V1 in HIGH comparison is confirmed, but other valves' HIGH/EQUAL cases are untested.
```
